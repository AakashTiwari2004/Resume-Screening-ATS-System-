# ATS System (Minimal Production-Style Scaffold)

Project scaffold for an AI Resume Screening & ATS System (FastAPI + React + ChromaDB + embeddings).

Quick start (development):

- Backend: run from `backend/`:

```bash
python -m venv .venv
source .venv/bin/activate    # or .\.venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- Frontend: from `frontend/`:

```bash
npm install
npm start
```

- Docker (compose):

```bash
docker-compose -f docker/docker-compose.yml up --build
```

Notes:
- Business logic for scoring is intentionally left modular and as a placeholder in `backend/app/services/scoring.py`.
- Use `data/` for persisted files and chroma DB persisted files.
