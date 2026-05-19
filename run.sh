#!/usr/bin/env bash
set -euo pipefail

# Run the application using Docker Compose if available, otherwise show instructions.
if command -v docker >/dev/null 2>&1 && command -v docker-compose >/dev/null 2>&1; then
  echo "Starting services with docker-compose..."
  docker compose up --build
else
  echo "Docker or docker-compose not found. To run locally follow README instructions."
  echo "Backend (dev): cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
  echo "Frontend (dev): cd frontend/it-assist-bot && npm install && npm run dev"
  exit 1
fi
