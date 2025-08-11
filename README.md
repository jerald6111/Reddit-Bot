# Private Reddit Bot Dashboard

A private dashboard to manage a Reddit reply bot.

- Backend: FastAPI (Python) on Render
- Database: PostgreSQL on Render
- Frontend: Next.js + Tailwind CSS on Vercel

## Folders
- `backend/` — FastAPI app, PRAW bot, PostgreSQL models, REST API
- `frontend/` — Next.js app with Tailwind CSS

## Quick Start (Local)

1) Backend
- Create `.env` from `.env.example` in `backend/`
- Create a Postgres DB and update `DATABASE_URL` in `.env`
- Install Python 3.11+
- Create venv and install requirements
- Run `uvicorn app.main:app --reload`

2) Frontend
- Create `.env.local` from `.env.local.example` in `frontend/`
- Set `NEXT_PUBLIC_API_BASE` to your backend URL (e.g. http://localhost:8000)
- Run `npm install` then `npm run dev`

## Deploy
- Render: Create a Web Service pointing to `backend/`, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Vercel: Import `frontend/`, set `NEXT_PUBLIC_API_BASE` to your Render backend URL

See detailed deployment steps at the bottom of this README after you finish configuration.

---

## Notes
- Only a single user is supported (admin). Create via `/auth/seed-admin` once, then remove/disable in production.
- Ensure only one backend instance runs the bot to avoid duplicated actions.
- PRAW must be configured with your Reddit app credentials.

---

## Detailed Deployment

1) Database (Render PostgreSQL)
- Create a new PostgreSQL instance on Render
- Copy the internal connection string and form a SQLAlchemy URL (psycopg2 driver) for `DATABASE_URL`
- Initialize tables automatically on first app start, or run `sql/schema.sql` manually

2) Backend (Render Web Service)
- New Web Service -> Connect this repo, root `backend/`
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Add Environment Variables: see `backend/.env.example`
- Deploy, then visit `/healthz` to confirm
- Seed admin user once: POST `/auth/seed-admin` with JSON `{ "username": "admin", "password": "..." }`

3) Frontend (Vercel)
- Import project, set root to `frontend/`
- Set Environment Variable: `NEXT_PUBLIC_API_BASE` to your Render backend URL
- Deploy

4) Production Hardening
- Restrict CORS to your Vercel domain in `app/main.py`
- Disable `/auth/seed-admin` by removing the route after seeding
- Rotate `JWT_SECRET_KEY` and secrets periodically
