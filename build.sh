#!/usr/bin/env bash
set -euo pipefail

# Build Docker images for backend and frontend without starting containers.
echo "Building backend image..."
docker build -t internal-it-assist-backend -f backend/Dockerfile .

echo "Building frontend image..."
docker build -t internal-it-assist-frontend -f frontend/it-assist-bot/Dockerfile .

echo "Build complete."
