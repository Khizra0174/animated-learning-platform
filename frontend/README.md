# Frontend — Lesson 1 player (v1 starter)

The animated learning platform's frontend, at v1: the Lesson 1 lesson-player
prototype — "How a Request Travels", 11 steps (9 animated scenes + quiz +
recap) — served as a single static file. The player renders a lesson from
data (the `LESSON` object in the HTML), so a new lesson is new data, not new
code.

> Note: this static file is the **prototype**. The v2 artifact adds autoplay
> (0.5×–2× speed), a narrator with different voices, and lesson summaries
> feeding spaced-review cards. The full Next.js app from the blueprint is the
> next step after this starter; it will consume the same lesson-as-data
> schema from the `backend/` API instead of embedding it in the page.

## Run locally

```bash
npm run serve
# open http://localhost:8080
```

`npm run serve` uses `npx serve` — no dependencies to install first.

## Run in Docker

```bash
docker build -t alp-frontend .
docker run -p 8080:80 alp-frontend
# open http://localhost:8080
```

## How to add a lesson

Lessons are data, not pages. In the Next.js app (next step), a lesson is a
JSON object following the blueprint §5 schema — `Course → Milestone → Topic →
Lesson`, each lesson an ordered list of steps, each step a scene (nodes,
flows, counters), a quiz, or a recap with summary key points. In this static
prototype the same object lives inline as `LESSON` in `index.html`; copy the
Lesson 1 object, change its `id`/`title`/`steps`, and the player renders it
unchanged.

## Player controls

- Next / Back buttons, clickable step dots, arrow keys
- Space = pause, `R` = replay the step
- Cache hit-rate slider on the cache-hit step (drag it: DB reads move live)
- Quiz step with instant explanation; progress resumes from `localStorage`
- Dark / light toggle
