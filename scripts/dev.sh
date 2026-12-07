#!/usr/bin/env sh
set -eu
python -m pip install -r backend/requirements.txt
python -m pip install pytest httpx ruff
uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
