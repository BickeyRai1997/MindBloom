# MindBloom

AI-assisted student wellbeing and academic support application.

## Tech stack
- Frontend: Flutter (GetX), served as a web build
- Backend: Laravel (REST API)
- Database: PostgreSQL
- NLP service: Python (FastAPI, scikit-learn)
- Run with: Docker Compose

## Requirements
- Docker Desktop (includes Docker Compose)

## Run
1. Clone the repository
   ```
   git clone <repo-url>
   cd MindBloom
   ```
2. (Optional) create the environment file. Default values also work without it.
   ```
   copy .env.example .env      (Windows)
   cp .env.example .env        (Linux/Mac)
   ```
3. Start everything
   ```
   docker compose up --build
   ```
   The first build takes several minutes (the NLP models are trained during the build).

## Access
- App: http://localhost:3000
- Backend API: http://localhost:8000
- NLP API docs: http://localhost:8001/docs

## Environment variables
| Variable | Description |
| --- | --- |
| DB_DATABASE | PostgreSQL database name |
| DB_USERNAME | PostgreSQL user |
| DB_PASSWORD | PostgreSQL password |
| APP_KEY | Laravel application key (a development key is used if empty) |

## Project structure
- frontend/  Flutter app (Dockerfile builds the web version)
- backend/   Laravel API
- nlp/       NLP service, datasets (GoEmotions, Dreaddit)

## Stop
```
docker compose down
```
