#!/usr/bin/env bash
set -euo pipefail

# Start the backend locally (expects dependencies installed)
cd "$(dirname "$0")"
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
