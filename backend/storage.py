from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

DB_PATH = Path(__file__).resolve().parent / "data.sqlite3"


def _conn() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = _conn()
    cur = conn.cursor()
    cur.execute(
        """CREATE TABLE IF NOT EXISTS runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            uid TEXT NOT NULL,
            created_at TEXT NOT NULL,
            followup INTEGER NOT NULL,
            input_json TEXT NOT NULL,
            output_json TEXT NOT NULL
        )"""
    )
    cur.execute("CREATE INDEX IF NOT EXISTS idx_runs_uid_created ON runs(uid, created_at)")
    conn.commit()
    conn.close()


def save_run(uid: str, created_at: str, followup: bool, input_payload: Dict[str, Any], output_payload: Dict[str, Any]) -> int:
    conn = _conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO runs(uid, created_at, followup, input_json, output_json) VALUES (?, ?, ?, ?, ?)",
        (uid, created_at, 1 if followup else 0, json.dumps(input_payload, ensure_ascii=False), json.dumps(output_payload, ensure_ascii=False)),
    )
    conn.commit()
    rid = int(cur.lastrowid)
    conn.close()
    return rid


def list_runs(uid: str, limit: int = 50) -> List[Dict[str, Any]]:
    conn = _conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, created_at, followup FROM runs WHERE uid=? ORDER BY id DESC LIMIT ?",
        (uid, int(limit)),
    )
    rows = cur.fetchall()
    conn.close()
    return [
        {
            "id": int(r["id"]),
            "created_at": r["created_at"],
            "followup": bool(r["followup"]),
        }
        for r in rows
    ]


def get_run(uid: str, rid: int) -> Optional[Dict[str, Any]]:
    conn = _conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, created_at, followup, input_json, output_json FROM runs WHERE uid=? AND id=?",
        (uid, int(rid)),
    )
    r = cur.fetchone()
    conn.close()
    if not r:
        return None
    return {
        "id": int(r["id"]),
        "created_at": r["created_at"],
        "followup": bool(r["followup"]),
        "input": json.loads(r["input_json"]),
        "output": json.loads(r["output_json"]),
    }
