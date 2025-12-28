# ML – Y Học Hệ (Render-ready)

## Run locally
```bash
pip install -r requirements.txt
uvicorn backend.app:app --reload
```
Open: http://127.0.0.1:8000

## Deploy to Render
1) Push this repo to GitHub
2) In Render: New + -> Blueprint -> select repo (Render reads `render.yaml`)
3) Deploy. Your public URL will serve the UI and API.

### Notes
- API endpoints:
  - GET `/api/health`
  - POST `/api/triage`
  - POST `/api/run`
  - GET `/api/runs`
  - GET `/api/runs/{id}`
- Storage: SQLite at `backend/data.sqlite3` (ephemeral on free tier). Use a persistent disk or DB if you need durability.
