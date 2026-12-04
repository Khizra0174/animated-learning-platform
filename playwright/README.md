# Playwright — end-to-end tests

Playwright + TypeScript E2E tests for the animated learning platform.
Official Playwright methodology: constructor-injected page objects
(`src/pages/`), fixture composition (`src/fixtures.ts`), no wrapper library.

## Run

Start the frontend and backend first:

```bash
# Terminal 1 — frontend on :8080
cd ../frontend && npm run serve
# Terminal 2 — backend on :8000
cd ../backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata learning/fixtures/catalogue_seed.json
python manage.py runserver
```

Then, in this folder:

```bash
npm ci
npx playwright install --with-deps chromium
npm test            # lesson-player smoke tests only (chromium project)
npm run test:ui     # interactive UI mode
npm run test:headed # headed browser
npm run typecheck   # tsc --noEmit
```

API tests are a separate project — they need the backend running:

```bash
npx playwright test --project=api
npx playwright test tests/api.spec.ts
```

Environment (copy `.env.example` to `.env`, never commit it):

- `FRONTEND_URL` — default `http://localhost:8080`
- `API_URL` — default `http://localhost:8000`

## What is covered

| Spec | Covers |
|---|---|
| `tests/lesson-player.spec.ts` (@smoke) | Player loads on step 1, Next advances 1→2, step dots navigate, quiz answers correctly + explanation, cache slider moves DB reads live (80%→200, 95%→50, 50%→500), pause toggles Pause/Play |
| `tests/api.spec.ts` (@api) | `GET /api/v1/catalogue/` returns the domain hierarchy; Lesson 1 detail returns 200 |

## How to add a test

1. Add locators to the page object in `src/pages/` (constructor-injected
   `page`, selectors that exist in the real markup — never invent ids).
2. If a new page object is needed, add it to `src/fixtures.ts` and use it in
   the spec via destructuring — specs import `{ test, expect }` from
   `../src/fixtures`, never from `@playwright/test` directly.
3. Tag smoke tests `@smoke`, API tests `@api`.

## Docker

```bash
docker build -t alp-playwright .
docker run -e FRONTEND_URL=http://frontend -e API_URL=http://backend:8000 alp-playwright
# Or via the repo-root compose file (profile-only service):
docker compose --profile test run --rm playwright
```
