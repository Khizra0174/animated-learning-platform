# Animated Learning Platform — Django REST backend starter

Week 2 of the MVP plan, brought forward as a runnable starter: the Django REST
Framework API in front of Supabase Postgres, exactly as specified in the v2
blueprint (`animated-learning-platform`, 2026-11-27).

**What it is:** catalogue hierarchy, lessons as validated JSON, progress,
spaced reviews (1d → 3d → 7d → 14d → 30d), daily challenges, JWT auth.
**What it is not:** a deployed service. No Supabase project is connected, no
credentials are in this folder, and nothing here talks to Supabase Auth —
Django owns auth (JWT via SimpleJWT) and Supabase is Postgres only.

## Stack
- Django 5 + Django REST Framework + SimpleJWT
- Postgres via `psycopg` — Supabase when `DATABASE_URL` is set, SQLite
  otherwise (local dev / tests only)
- `django-cors-headers` for the Next.js frontend

## Quick start (local, no Supabase yet)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # edit SECRET_KEY only for now
python manage.py migrate
python manage.py loaddata catalogue_seed
python manage.py createsuperuser
python manage.py runserver
```
Then: `GET http://127.0.0.1:8000/api/v1/catalogue/` (no auth needed for the
read-only catalogue), `POST /api/v1/auth/token/` for JWT.

## Connect Supabase (when ready)
1. In Supabase: create a project, copy its Postgres connection string
   (Settings → Database → Connection string, **transaction pooler, port 6543**,
   or direct, port 5432 — either works with Django; pooler is the safer
   default behind a web host).
2. Put it in `.env` as `DATABASE_URL=postgresql://postgres:<password>@<host>:6543/postgres?sslmode=require`
   — never commit `.env`.
3. `python manage.py migrate` — the hierarchy tables are created in Supabase
   Postgres by Django migrations, exactly as the blueprint says.

## API (matches the v2 blueprint)
| Endpoint | What it does |
|---|---|
| `GET /api/v1/catalogue/` | Domains → specializations → courses → milestones → topics → lessons, `?locale=en` (default `en`) |
| `GET /api/v1/lessons/<slug>/` | Full lesson JSON: steps, scenes, narration scripts, quiz, summary key points |
| `POST /api/v1/progress/` | Save step/completion; completing a lesson creates its review cards |
| `GET /api/v1/reviews/due/` | Today's spaced-review queue for the logged-in user |
| `POST /api/v1/reviews/<id>/grade/` | Grade Again/Hard/Good/Easy — reschedules the card |
| `GET /api/v1/challenges/today/` | Today's challenge per specialization |
| `POST /api/v1/auth/token/` / `.../refresh/` | JWT login (SimpleJWT) |

## Data model
`Domain → Specialization → Course → Milestone → Topic → Lesson`
(real foreign keys, not naming conventions), plus `Progress`, `ReviewCard` /
`ReviewLog`, `DailyChallenge` / `ChallengeAttempt`, `Profile` (plan, locale,
`stripe_customer_id` on the Django user) and `Subscription` (written by Stripe
webhooks — webhook view is a stub to fill in, not wired to Stripe yet).

Lesson bodies stay as JSON (`lesson_json`, validated against the lesson
schema in CI — the schema itself lives in the frontend repo), with `sources`
keeping the research trail and `summary_key_points` seeding review cards.

## Spaced-review intervals
`[1, 3, 7, 14, 30]` days. Again → back to 1 day; Hard → same step;
Good → next step; Easy → skip one step. See `learning/reviews.py` and
`learning/tests.py` (the interval logic is unit-tested without a database).

## Tests
```bash
python manage.py test learning
```
Covers the review scheduler and the catalogue/lesson endpoints.

## Decisions still open (yours, not assumed)
- Which real course is built first (the seed has the v2 examples only:
  Technology → Software Engineering, and Literature → Japanese).
- Supabase project / connection string — not created here.
- Stripe keys and the webhook secret — stub only.
- Hosting for Django (Render / Railway / Fly.io per the blueprint).

## Docker

```bash
docker build -t alp-backend .
docker run -p 8000:8000 alp-backend
# Runs migrations, then serves with gunicorn on :8000.
# SQLite fallback when DATABASE_URL is unset; set it (in a .env file, never
# committed) to point at Supabase Postgres instead.
```

See the repo-root `docker-compose.yml` to run frontend + backend together.
