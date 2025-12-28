from __future__ import annotations

import os
import secrets
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

from fastapi import FastAPI, Cookie, Response, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .engine import run_engine
from .triage import triage
from .storage import init_db, save_run, list_runs, get_run


ROOT_DIR = Path(__file__).resolve().parents[1]
WEB_DIR = ROOT_DIR / "web"

APP_ENV = os.environ.get("APP_ENV", "prod").lower()  # dev/prod
COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "true").lower() == "true"


# ----------------------------
# Simple in-memory rate limit (per instance)
# ----------------------------
# Defaults: 30 requests / 10 minutes per uid (or IP if uid missing)
RATE_LIMIT_MAX = int(os.environ.get("RATE_LIMIT_MAX", "30"))
RATE_LIMIT_WINDOW_SEC = int(os.environ.get("RATE_LIMIT_WINDOW_SEC", str(10 * 60)))

_rl_bucket: Dict[str, Tuple[float, int]] = {}


def _rate_limit_key(uid: Optional[str], req: Request) -> str:
    if uid:
        return f"uid:{uid}"
    # fall back to client IP
    ip = req.client.host if req.client else "unknown"
    return f"ip:{ip}"


def _check_rate_limit(key: str) -> None:
    now = time.time()
    start, count = _rl_bucket.get(key, (now, 0))
    if now - start > RATE_LIMIT_WINDOW_SEC:
        start, count = now, 0
    count += 1
    _rl_bucket[key] = (start, count)
    if count > RATE_LIMIT_MAX:
        raise HTTPException(status_code=429, detail="rate_limited")


# ----------------------------
# App
# ----------------------------

app = FastAPI(title="ML – Y Học Hệ", version="0.2.0")

# CORS: if UI & API are served by the same Render service, you typically don't need CORS.
# If you do need it (separate frontend), set ALLOWED_ORIGINS="https://your-frontend.com,https://www.your-frontend.com"
allowed = [o.strip() for o in os.environ.get("ALLOWED_ORIGINS", "").split(",") if o.strip()]
if allowed:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


@app.on_event("startup")
def _startup() -> None:
    init_db()


def _get_or_set_uid(ml_yhh_uid: Optional[str], response: Response) -> str:
    if ml_yhh_uid:
        return ml_yhh_uid
    uid = secrets.token_urlsafe(16)
    response.set_cookie(
        key="ml_yhh_uid",
        value=uid,
        httponly=True,
        samesite="lax",
        secure=(COOKIE_SECURE if APP_ENV == "prod" else False),
        max_age=60 * 60 * 24 * 365,
        path="/",
    )
    return uid


class RunRequest(BaseModel):
    followup: bool = False
    include_details: bool = True
    debug: bool = False
    input: Dict[str, Any] = Field(default_factory=dict)
    flags: Dict[str, Any] = Field(default_factory=dict)


@app.get("/api/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/api/triage")
def api_triage(body: Dict[str, Any]) -> Dict[str, Any]:
    # body expected: {"flags": {...}}
    flags = body.get("flags", {}) if isinstance(body, dict) else {}
    return triage(flags)


@app.post("/api/run")
def api_run(req: Request, payload: RunRequest, response: Response, ml_yhh_uid: Optional[str] = Cookie(default=None)) -> Dict[str, Any]:
    uid = _get_or_set_uid(ml_yhh_uid, response)

    # rate limit
    _check_rate_limit(_rate_limit_key(uid, req))

    # safety triage
    t = triage(payload.flags or {})
    if t.get("has_red_flag"):
        # Return triage result only; do not run engine deep
        return {"triage": t, "blocked": True}

    # run engine
    out = run_engine(payload.input, followup=payload.followup, include_details=payload.include_details, debug=payload.debug)

    # persist
    created_at = datetime.now(timezone.utc).isoformat()
    rid = save_run(uid, created_at, payload.followup, payload.input, out)

    return {"triage": t, "blocked": False, "run_id": rid, "created_at": created_at, "output": out}


@app.get("/api/runs")
def api_runs(ml_yhh_uid: Optional[str] = Cookie(default=None)) -> Dict[str, Any]:
    if not ml_yhh_uid:
        return {"runs": []}
    return {"runs": list_runs(ml_yhh_uid)}


@app.get("/api/runs/{run_id}")
def api_run_get(run_id: int, ml_yhh_uid: Optional[str] = Cookie(default=None)) -> Dict[str, Any]:
    if not ml_yhh_uid:
        return {"error": "no_user"}
    r = get_run(ml_yhh_uid, run_id)
    return r or {"error": "not_found"}


# IMPORTANT: mount UI LAST so it doesn't shadow /api/*
app.mount("/", StaticFiles(directory=str(WEB_DIR), html=True), name="web")
