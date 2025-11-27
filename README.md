# Health Guard — Predictive Health Monitoring System (Full Scaffold)

This repository contains a full scaffold for the Health Guard project:
- Backend: FastAPI (with example endpoints, ML pipeline script, tests)
- Frontend: React (simple app connecting to backend)
- Infra: docker-compose for local dev (backend, frontend, mongo)
- CI: GitHub Actions workflow (lint/test + docker build)
- Utilities: init_repo.sh, CONTRIBUTING.md, .env.example

Quickstart (local):
1. Copy repository locally or unzip the scaffold.
2. cd infra
3. docker-compose up --build

See individual READMEs in /backend and /frontend for details.
