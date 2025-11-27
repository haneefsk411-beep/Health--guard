# Backend — Health Guard (FastAPI)

Features:
- REST API skeleton with vitals ingestion
- Simple ML training script saving model artifact
- Dockerfile for containerization
- pytest tests examples

Run locally:
$ cd backend
$ python -m venv venv
$ source venv/bin/activate  # or venv\Scripts\activate on Windows
$ pip install -r app/requirements.txt
$ uvicorn app.main:app --reload --port 8000
