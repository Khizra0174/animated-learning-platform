# Animated Learning Platform

A dynamic animated learning platform: any course can be taught with animation.

Course hierarchy: **Domain → Specialization → Course → Milestone → Topic →
Lesson**. For each course, research the famous/authoritative sites for that
subject, gather the data, then make optimal lessons — concise but precise and
accurate, with animated diagrams, autoplay with speed control, a narrator
with different voices, a summary of key points at the end of every lesson,
spaced reviews + active recall, and daily challenges per domain /
specialization. Multilingual by design. Example: Technology → AI / Software
Engineering / Solution Architect, and Literature → Japanese.

## Layout

- `frontend/` — Lesson 1 lesson-player prototype, served as a static site
  (v1 starter; the Next.js app from the blueprint is the next step).
- `backend/` — Django REST Framework API, Supabase Postgres via `DATABASE_URL`
  (SQLite fallback locally). Django owns auth (JWT); no Supabase Auth.
- `playwright/` — Playwright + TypeScript end-to-end tests (official
  methodology: constructor-injected page objects, fixture composition).
- `docs/` — research-first outline for the first course (System Design) and
  the Lessons 2–3 draft.

## Quick start

```bash
# Backend
cd backend
cp .env.example .env   # edit SECRET_KEY only for now
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata learning/fixtures/catalogue_seed.json
python manage.py runserver   # http://127.0.0.1:8000/api/v1/catalogue/

# Frontend (in a second terminal)
cd frontend
npm run serve                # http://localhost:8080

# E2E tests (frontend + backend running first)
cd playwright
npm ci
npx playwright install --with-deps chromium
npm test
```

Or everything at once with Docker Compose (playwright runs on demand only):

```bash
docker compose up --build
docker compose --profile test run --rm playwright
```

## Note

The blueprint PDF is **not** in this repo — it is a binary file and the
GitHub snapshot push cannot carry binaries. It lives in the project workspace
alongside the prototype. The seed holds the catalogue structure only; lesson
`steps` are still empty until Lessons 2–3 are loaded.
