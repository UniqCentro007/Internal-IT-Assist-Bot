# Internal IT Assist Bot

This repository contains a FastAPI backend and a Vite React frontend for an internal IT assistant that accepts PDF uploads, indexes their content with FAISS, and answers questions via semantic search.

## Local development

1. Install backend dependencies and run the API:

```bash
python -m pip install -r backend/requirements.txt
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

2. Start the frontend dev server:

```bash
cd frontend/it-assist-bot
npm install
npm run dev
```

## API

- `POST /api/upload-pdf` — multipart form upload with `file` field (PDF).
- `POST /api/chat` — JSON `{ "question": "..." }` to query indexed documents.

## Docker

Build and start both services with Docker Compose:

```bash
docker compose up --build
```

The backend will be available at `http://localhost:8000` and the frontend at `http://localhost:3000`.

## Notes

- The LLM implementation in `backend/app/services/llm.py` is a local stub to avoid external API keys during local testing. Replace it with an API-backed implementation if desired.
- FAISS index and metadata are stored under `backend/vector_store/`.
