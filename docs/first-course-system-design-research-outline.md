# First real course — System Design (research-first outline)

Prepared 2026-11-27 (Fri) for the animated learning platform.
Status: **draft for the user's approval** — not loaded into the Django seed yet.
The seed today holds only the structure for this course (Technology →
Software Engineering → `system-design`, Milestone 1 Foundations, Topic
"How a Request Travels", 1 lesson with empty `steps`); this outline is the
content that fills `lesson_json`, `sources` and `summary_key_points` for
each lesson.

## Why this course first (proposal, not decided)

- It is the course already in the seed and the prototype: Lesson 1
  "How a Request Travels" exists as an 11-step animated lesson.
- It sits in the user's own example hierarchy: Technology → Software
  Engineering (the other first-course candidates are AI and Solution
  Architect under the same domain, and Japanese under Literature).
- It is **not** a copy of the reference site's lessons. Every lesson below
  is sourced from several authoritative sources, cross-checked, and
  rewritten concise/precise — the research-first pipeline from the v2 spec.
- If the user picks AI or Japanese first instead, this outline stays as the
  second course; nothing in it is built yet.

## Authoritative sources used (research trail)

- System Design Primer — https://github.com/donnemartin/system-design-primer
  (open-source, CC BY 4.0; topic index: scalability, CAP, consistency,
  availability, DNS, CDN, load balancing, caching, queues, databases)
- Martin Kleppmann, *Designing Data-Intensive Applications* (2nd ed., 2026)
  — the industry-standard book for data-system trade-offs
- MIT 6.5840 Distributed Systems — free lecture notes, papers and labs
  (graduate-level depth; use for the consistency/replication lessons)
- Alex Xu, *System Design Interview* Vol. 1 & 2 / ByteByteGo — worked
  examples and visual explanations (interview-style applied designs)
- Harvard scalability lecture, via the Primer — vertical/horizontal scaling,
  caching, load balancing, replication, partitioning
- AWS / Google Cloud / Azure architecture centres and Google's SRE book —
  reference architectures and reliability practice
- Engineering blogs (Netflix, Uber, Meta, Stripe, Cloudflare) — real-world
  architectures for the applied-design milestone

Note on accuracy: lesson text must be re-checked against the named source
at authoring time; this outline is the plan and source list, not the final
lesson wording. No lesson copies text from any single source.

## Course shape

- Domain: Technology · Specialization: Software Engineering
- Course slug: `system-design` (already in the seed)
- 4 milestones · 12 lessons · ~10 min each · ~2 hours total
- Every lesson: animated steps + autoplay (0.5×–2×) + narrator script,
  a closing summary (3–4 key points → spaced-review cards, 1d → 3d → 7d →
  14d → 30d), a 3-question quiz, and one daily-challenge prompt per
  specialization where it fits.
- Lesson 1 is the existing prototype, carried over unchanged in structure.

## Milestone 1 — Foundations (seed: `m1-foundations`)

| # | Lesson (slug) | What it teaches, concisely | Key sources |
|---|---|---|---|
| 1 | How a Request Travels (`how-a-request-travels`) — **exists** | Client → DNS → CDN → load balancer → web server → cache → DB, and back; latency vs throughput | Primer (scalability start here); Harvard scalability lecture |
| 2 | Performance vs Scalability (`performance-vs-scalability`) | Fast for one user ≠ fast under load; vertical vs horizontal scaling; stateless services | Primer: Performance vs scalability; DDIA ch. 1 |
| 3 | Latency, Throughput & Availability in Numbers (`latency-throughput-availability`) | p50/p99, throughput, the "nines" table (99% vs 99.9% vs 99.99% downtime) | Primer: Availability in numbers; Google SRE book |

## Milestone 2 — Traffic & Caching (`m2-traffic-caching`)

| # | Lesson (slug) | What it teaches, concisely | Key sources |
|---|---|---|---|
| 4 | DNS & CDN (`dns-and-cdn`) | How names resolve; push vs pull CDNs; why static content never touches your servers | Primer: DNS, CDN |
| 5 | Load Balancers & Reverse Proxies (`load-balancers`) | L4 vs L7, active-passive vs active-active, LB vs reverse proxy | Primer: Load balancer, Reverse proxy |
| 6 | Caching That Actually Works (`caching-that-works`) | Client/CDN/app/DB cache; cache-aside, write-through, write-behind; invalidation & TTL; the hit-rate slider from Lesson 1, generalised | Primer: Cache; DDIA (caching/storage); Redis docs |

## Milestone 3 — Data (`m3-data`)

| # | Lesson (slug) | What it teaches, concisely | Key sources |
|---|---|---|---|
| 7 | SQL vs NoSQL — Picking a Store (`sql-vs-nosql`) | Relational vs key/value, document, wide-column, graph; when each wins | Primer: Database / NoSQL; DDIA Part I |
| 8 | Replication & Sharding (`replication-and-sharding`) | Master/slave, master/master, federation, sharding keys, hot partitions | Primer: RDBMS; DDIA (replication, partitioning) |
| 9 | Consistency, CAP & Trade-offs (`consistency-cap-tradeoffs`) | CAP theorem, CP vs AP, weak/eventual/strong consistency; every choice is a trade-off | Primer: CAP, Consistency patterns; MIT 6.5840 |

## Milestone 4 — Putting It Together (`m4-applied-design`)

| # | Lesson (slug) | What it teaches, concisely | Key sources |
|---|---|---|---|
| 10 | Async by Design: Queues & Backpressure (`queues-and-backpressure`) | Message queues, task queues, backpressure; decoupling slow work from requests | Primer: Asynchronous processing; DDIA (stream processing) |
| 11 | Design a URL Shortener (`design-url-shortener`) | Full worked design: requirements → API → storage → scaling → failure modes | Primer: design-a-Pastebin/URL-shortener-style exercises; Alex Xu Vol. 1 |
| 12 | Design a News Feed (`design-news-feed`) | Fan-out on write vs on read, timelines, caching feeds; the course capstone | Primer: design-a-Twitter-timeline exercise; ByteByteGo; engineering blogs |

## Daily challenges (Software Engineering specialization)

- "What breaks first?" — given a traffic number, name the first bottleneck.
- "Cache or not?" — pick the caching strategy for a scenario, with the cost of being wrong.
- "CP or AP?" — pick the consistency side for a service (payments vs likes) and justify it in one line.
- One applied mini-design per week (shortener → feed → chat), graded against the lesson checklists.

## What still needs the user

1. **Course choice:** System Design first (this outline), or AI / Solution Architect / Japanese first?
2. **Depth check:** is 12 lessons / ~2 hours the right size, or shorter (8) for the MVP?
3. **Supabase:** still not created — nothing here needs it until the backend is hosted; the outline loads into the local SQLite seed first.

## Next build step (once approved)

Author Lesson 2–3 fully (steps, scenes, narration, quiz, summary) from the
sources above, load them into `learning/fixtures/catalogue_seed.json`
(`lesson_json`, `sources`, `summary_key_points`), and re-run
`python manage.py test learning` — the seed currently has empty `steps`
for both seed lessons, so the player has structure but no real content
beyond Lesson 1 in the v2 page.
