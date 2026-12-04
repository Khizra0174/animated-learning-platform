# Lessons 2–3 — draft, ready to load once the first course is approved

Prepared 2026-11-28 (Sat) for the animated learning platform.
Status: **draft only — NOT loaded into the Django seed yet.** The seed still
holds only Lesson 1 (`how-a-request-travels`) with empty `steps`, and the
System Design first-course decision is still with the user (see
`first-course-system-design-research-outline.md`).

Why this draft exists now: the outline's stated next build step is
"author Lesson 2–3 fully (steps, scenes, narration, quiz, summary) …
then load them into `catalogue_seed.json`". This file does the authoring
in advance, in the exact player format of Lesson 1 in
`animated-learning-platform-blueprint/lesson-player-prototype.html`
(`steps` of kind `scene` / `quiz` / `recap`; each scene step has
`title`, `body` (also the narrator script), `keyIdea`, and a `scene`
with `nodes`, `flows`, `counters`; quiz steps have `options`,
`answer` (0-based index) and `explanation`).

## What was verified at authoring time (2026-11-28)

- Performance = how fast the system is now at current load;
  scalability = whether it keeps that performance as load grows.
  A system can be fast at 100 users and collapse at 1,000.
  Sources: System Design Primer ("Performance vs scalability");
  DDIA ch. 1 (Kleppmann).
- Vertical scaling (scale up: more CPU/RAM on one machine) is simple
  and needs no code change, but has a hard ceiling and is a single
  point of failure. Horizontal scaling (scale out: more identical
  instances behind a load balancer) has no fixed ceiling and survives
  losing one instance, but requires stateless services.
  Sources: Primer; DDIA ch. 1.
- Stateless: a server stores no user state in its own memory between
  requests; state lives in a shared store (database, cache, token), so
  any instance can serve any request.
- Latency / response time: Kleppmann (DDIA ch. 1) distinguishes them —
  latency is time spent waiting to be handled, response time is what
  the client sees (network + queueing + service time). In system-design
  discussion the words are often used interchangeably; the lesson says
  so explicitly and says where it is measured from.
- Percentiles: p50 is the median (half of requests faster, half slower);
  p95/p99/p999 are the thresholds 95%/99%/99.9% of requests are faster
  than. The worked example (20 requests, mostly ~40 ms, two at 950 ms
  and 1,200 ms; p50 = 42 ms, p99 = 1,200 ms) is taken from the
  latency/throughput source checked on 2026-11-28.
- Throughput = work completed per unit of time (requests/sec).
  Little's Law: L = λ × W — average requests in flight = arrival rate
  × average time in the system. Worked example in Lesson 3:
  100 req/s × 0.2 s = 20 requests in flight on average.
- Availability "nines" (365-day year, Google SRE table, re-checked
  2026-11-28 against multiple sources): 99% = 3.65 days down/year;
  99.9% = 8.76 hours/year (43.2 min/month); 99.99% = 52.6 min/year
  (4.32 min/month); 99.999% = 5.26 min/year. Each extra nine divides
  the allowance by ten.
- No lesson copies text from any single source. All wording below is
  rewritten concise/precise, per the v2 research-first pipeline.

## New topics needed when loading (not in the seed yet)

- Milestone `m1-foundations`, Topic 2: `t2-performance-scalability`
  ("Performance vs Scalability"), order 2 — holds Lesson 2.
- Milestone `m1-foundations`, Topic 3: `t3-latency-numbers`
  ("Latency, Throughput & Availability in Numbers"), order 3 — holds Lesson 3.
- Lessons: pk 3 `performance-vs-scalability`, pk 4
  `latency-throughput-availability`, both `estimated_minutes: 10`,
  `order` 2 and 3 within their topics.

---

## Lesson 2 — Performance vs Scalability

Slug: `performance-vs-scalability` · Course: `system-design` ·
Milestone: `m1-foundations` · 10 min · 11 steps (9 scenes + quiz + recap)

Sources:
- System Design Primer — https://github.com/donnemartin/system-design-primer
- Martin Kleppmann, *Designing Data-Intensive Applications*, ch. 1
  (performance as a distribution; load and scalability)

Summary key points (→ spaced-review cards, 1d → 3d → 7d → 14d → 30d):
1. "Performance is how fast one request is now; scalability is whether it stays fast as load grows."
2. "Vertical scaling is simple but has a ceiling and is a single point of failure."
3. "Horizontal scaling needs stateless services — any instance can serve any request."
4. "State does not disappear; it moves to a shared store, which becomes the next bottleneck."

```json
{
  "id": "performance-vs-scalability",
  "course": "system-design",
  "module": "foundations",
  "title": "Performance vs Scalability",
  "level": "beginner",
  "minutes": 10,
  "outcomes": [
    "Tell performance and scalability apart in one sentence each",
    "Choose vertical or horizontal scaling — and say what each costs",
    "Explain why stateless services are the key to scaling out"
  ],
  "steps": [
    {
      "kind": "scene",
      "title": "Fast for one user is not fast for a thousand",
      "body": "Your app answers in 40 milliseconds for one user. Launch day brings a thousand users at once — and the same app takes 4 seconds, then times out. Nothing in the code changed. What changed was the load. This lesson is about the two words people mix up when that happens: performance and scalability.",
      "keyIdea": "One fast request tells you nothing about a thousand requests.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "1 user"},
          {"id": "server", "type": "server", "x": 400, "y": 170, "label": "Server", "sub": "40 ms"},
          {"id": "crowd", "type": "client", "x": 700, "y": 170, "label": "1,000 users", "sub": "waiting…"}
        ],
        "flows": [{"from": "client", "to": "server"}, {"from": "crowd", "to": "server", "packets": 5, "speed": 2.2}],
        "counters": [{"label": "Response, 1 user", "value": "40 ms"}, {"label": "Response, 1,000 users", "value": "4 s"}]
      }
    },
    {
      "kind": "scene",
      "title": "Performance: how fast is it right now?",
      "body": "Performance is how fast the system answers at its current load — how long one request takes, and how much work it does per unit of resource. It is a measurement of now: latency for one request, throughput for the load you already have. You improve it by making the work cheaper — a faster query, a cache hit, less work per request.",
      "keyIdea": "Performance is a measurement of now.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "one request"},
          {"id": "server", "type": "server", "x": 400, "y": 170, "label": "Server", "sub": "doing the work"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "one query"}
        ],
        "flows": [{"from": "client", "to": "server"}, {"from": "server", "to": "db"}],
        "counters": [{"label": "Latency, one request", "value": "40 ms"}, {"label": "Load right now", "value": "1 user"}]
      }
    },
    {
      "kind": "scene",
      "title": "Scalability: does it stay fast when load grows?",
      "body": "Scalability is whether the system keeps acceptable performance as load grows — by adding resources. A system can be brilliantly fast at 100 users and collapse at 1,000, because it stores state in memory or makes a slow database query per request. Performance is an implementation property; scalability is an architectural one.",
      "keyIdea": "Scalability is a property of the design, not of one request.",
      "scene": {
        "nodes": [
          {"id": "users", "type": "client", "x": 90, "y": 170, "label": "Users", "sub": "100 → 1,000 → 10,000"},
          {"id": "server", "type": "server", "x": 400, "y": 170, "label": "Server", "sub": "same code"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "the bottleneck"}
        ],
        "flows": [{"from": "users", "to": "server", "packets": 5, "speed": 2}, {"from": "server", "to": "db", "packets": 3, "speed": 2.4}],
        "counters": [{"label": "Users", "value": "×10"}, {"label": "Response time", "value": "40 ms → 4 s"}]
      }
    },
    {
      "kind": "scene",
      "title": "Vertical scaling: one bigger machine",
      "body": "Vertical scaling — scaling up — gives one machine more CPU, more RAM, faster disks. It is the simplest move there is: no code change, no new machines, everything still runs in one place. For a small system, or a database that is hard to split, it is often the right first step.",
      "keyIdea": "Bigger machine, same design, no code change.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "Users", "sub": "growing"},
          {"id": "server", "type": "server", "x": 400, "y": 170, "label": "Server", "sub": "8 CPU → 32 CPU"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "same box"}
        ],
        "flows": [{"from": "client", "to": "server"}, {"from": "server", "to": "db"}],
        "counters": [{"label": "Code changes needed", "value": "0"}, {"label": "Machines", "value": "1"}]
      }
    },
    {
      "kind": "scene",
      "title": "The ceiling: every machine has a biggest size",
      "body": "Vertical scaling has a hard ceiling — there is a largest machine you can buy, and the biggest ones cost far more per unit of power. Worse, one machine is one failure: when it goes down, everything on it goes down. That is why vertical scaling alone is never the end of the story.",
      "keyIdea": "One machine is one point of failure, however big it is.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "Users", "sub": "still growing"},
          {"id": "server", "type": "server", "x": 400, "y": 170, "label": "Server", "sub": "maxed out ✕", "down": true},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "down with it"}
        ],
        "flows": [{"from": "client", "to": "server", "packets": 3, "speed": 2.4}],
        "counters": [{"label": "Bigger machine available?", "value": "No"}, {"label": "Service when it fails", "value": "Down"}]
      }
    },
    {
      "kind": "scene",
      "title": "Horizontal scaling: more machines, same job",
      "body": "Horizontal scaling — scaling out — adds more identical server instances behind a load balancer, which spreads requests across them. There is no fixed ceiling: add a machine, gain capacity. And losing one instance only loses a slice of capacity, not the whole service. This is how large systems grow.",
      "keyIdea": "More machines behind one front door.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "waiting"},
          {"id": "lb", "type": "lb", "x": 300, "y": 170, "label": "Load balancer", "sub": "spreading load"},
          {"id": "srvA", "type": "server", "x": 540, "y": 90, "label": "Server A", "sub": "healthy"},
          {"id": "srvB", "type": "server", "x": 540, "y": 250, "label": "Server B", "sub": "healthy"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "shared"}
        ],
        "flows": [{"from": "client", "to": "lb", "packets": 3, "speed": 2}, {"from": "lb", "to": "srvA", "packets": 4, "speed": 1.6}, {"from": "lb", "to": "srvB", "packets": 4, "speed": 1.6}],
        "counters": [{"label": "Instances", "value": "2"}, {"label": "If one fails", "value": "Still up"}]
      }
    },
    {
      "kind": "scene",
      "title": "The one requirement: stateless services",
      "body": "Horizontal scaling only works if any instance can serve any request. That means a stateless service: it keeps no user state in its own memory between requests. Every request carries all the context it needs, or the state lives in a shared store. Then you can add, remove, or replace instances freely — and the load balancer can send any request anywhere.",
      "keyIdea": "Stateless is what makes scaling out possible.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "request + token"},
          {"id": "lb", "type": "lb", "x": 300, "y": 170, "label": "Load balancer", "sub": "any server"},
          {"id": "srvA", "type": "server", "x": 540, "y": 90, "label": "Server A", "sub": "no memory kept"},
          {"id": "srvB", "type": "server", "x": 540, "y": 250, "label": "Server B", "sub": "no memory kept"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Shared store", "sub": "state lives here"}
        ],
        "flows": [{"from": "client", "to": "lb", "packets": 3, "speed": 2}, {"from": "lb", "to": "srvB", "packets": 4, "speed": 1.6}, {"from": "srvB", "to": "db", "packets": 2, "speed": 2}],
        "counters": [{"label": "State on the server", "value": "None"}, {"label": "Instances you can add", "value": "Freely"}]
      }
    },
    {
      "kind": "scene",
      "title": "State does not disappear — it moves",
      "body": "Pushing state out of the application servers does not eliminate it. It moves to the database, the cache, or a queue — and those become the next bottleneck. The art of scaling is choosing the right shared store for the access pattern, and knowing which bottleneck you are scaling next.",
      "keyIdea": "Scale the bottleneck, not everything at once.",
      "scene": {
        "nodes": [
          {"id": "srvA", "type": "server", "x": 180, "y": 90, "label": "Server A", "sub": "stateless ✓"},
          {"id": "srvB", "type": "server", "x": 180, "y": 250, "label": "Server B", "sub": "stateless ✓"},
          {"id": "cache", "type": "cache", "x": 480, "y": 90, "label": "Cache", "sub": "shared state"},
          {"id": "db", "type": "db", "x": 480, "y": 250, "label": "Database", "sub": "shared state"},
          {"id": "queue", "type": "server", "x": 700, "y": 170, "label": "Queue", "sub": "shared state"}
        ],
        "flows": [{"from": "srvA", "to": "cache", "packets": 3, "speed": 1.8}, {"from": "srvB", "to": "db", "packets": 3, "speed": 2.2}],
        "counters": [{"label": "App servers", "value": "Easy to scale"}, {"label": "Next bottleneck", "value": "Shared store"}]
      }
    },
    {
      "kind": "scene",
      "title": "So which do you pick?",
      "body": "Most real systems use both: vertically scale each instance to a cost-efficient size, then horizontally scale by adding instances. Scale the stateless tiers out first — they are easy — and scale the database deliberately, because spreading state across machines is the hard part. And always measure first: scale the bottleneck you actually have, not the one you imagine.",
      "keyIdea": "Measure the bottleneck, then scale that — in the right direction.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "measuring first"},
          {"id": "lb", "type": "lb", "x": 300, "y": 170, "label": "Load balancer", "sub": "horizontal"},
          {"id": "srvA", "type": "server", "x": 540, "y": 90, "label": "Server A", "sub": "right-sized"},
          {"id": "srvB", "type": "server", "x": 540, "y": 250, "label": "Server B", "sub": "right-sized"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "scaled deliberately"}
        ],
        "flows": [{"from": "client", "to": "lb", "packets": 3, "speed": 2}, {"from": "lb", "to": "srvA", "packets": 4, "speed": 1.6}],
        "counters": [{"label": "Rule", "value": "Measure first"}, {"label": "Stateless tiers", "value": "Scale out"}]
      }
    },
    {
      "kind": "quiz",
      "title": "Quick check",
      "body": "A service answers in 20 ms for 10 users, but times out at 1,000 users. Which statement is true?",
      "keyIdea": "Fast now is performance. Staying fast under load is scalability.",
      "quiz": {
        "options": ["It has good performance but poor scalability", "It has poor performance but good scalability", "Vertical scaling will fix it forever", "It needs a bigger cache, not more servers"],
        "answer": 0,
        "explanation": "20 ms for 10 users is good performance — it is fast now. Timing out at 1,000 users is poor scalability — it does not stay fast as load grows. Vertical scaling would only buy time until the next ceiling."
      }
    },
    {
      "kind": "recap",
      "title": "Recap — performance is now, scalability is growth",
      "body": "Performance is how fast one request is now. Scalability is whether it stays fast as load grows. Vertical scaling is simple but capped and fragile; horizontal scaling is near-limitless but needs stateless services — and the state you push out becomes the next bottleneck to scale.",
      "keyIdea": "Next lesson: Latency, Throughput & Availability — the numbers that say how fast is fast enough.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "1 user"},
          {"id": "server", "type": "server", "x": 400, "y": 170, "label": "Server", "sub": "stateless"},
          {"id": "crowd", "type": "client", "x": 700, "y": 170, "label": "1,000 users", "sub": "still fast"}
        ],
        "flows": [{"from": "client", "to": "server"}, {"from": "crowd", "to": "server", "packets": 4, "speed": 1.8}],
        "counters": [{"label": "Concepts met", "value": "3"}, {"label": "Scaling moves", "value": "2"}]
      }
    }
  ]
}
```

---

## Lesson 3 — Latency, Throughput & Availability in Numbers

Slug: `latency-throughput-availability` · Course: `system-design` ·
Milestone: `m1-foundations` · 10 min · 11 steps (9 scenes + quiz + recap)

Sources:
- System Design Primer — https://github.com/donnemartin/system-design-primer
  (Availability in numbers; Performance vs scalability)
- Martin Kleppmann, *Designing Data-Intensive Applications*, ch. 1
  (latency vs response time; percentiles p50/p95/p99/p999; throughput)
- Google SRE book — availability / "nines" table

Summary key points (→ spaced-review cards, 1d → 3d → 7d → 14d → 30d):
1. "Latency is how long one request takes; throughput is how many requests finish per second."
2. "Averages hide slow requests — measure latency as percentiles: p50 is typical, p99 is the tail."
3. "Little's Law: requests in flight = arrival rate × time in the system (L = λ × W)."
4. "99.9% allows 8.76 hours down a year; 99.99% allows 52.6 minutes — each extra nine costs ten times less downtime."

```json
{
  "id": "latency-throughput-availability",
  "course": "system-design",
  "module": "foundations",
  "title": "Latency, Throughput & Availability in Numbers",
  "level": "beginner",
  "minutes": 10,
  "outcomes": [
    "Read latency as percentiles — p50, p95, p99 — not as an average",
    "Use Little's Law to connect latency, throughput and concurrency",
    "Turn an availability target into a downtime budget in minutes"
  ],
  "steps": [
    {
      "kind": "scene",
      "title": "Three numbers run every system",
      "body": "Users complain in three ways: 'it is slow', 'it falls over at lunch', 'it was down'. Those are three numbers, not three moods: latency — how long one request takes; throughput — how many requests finish per second; availability — what fraction of the time it works at all. This lesson gives you the numbers, so you can say exactly how fast is fast enough.",
      "keyIdea": "Slow, overloaded, down — three numbers, three different fixes.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "waiting"},
          {"id": "server", "type": "server", "x": 400, "y": 170, "label": "Server", "sub": "working"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "answering"}
        ],
        "flows": [{"from": "client", "to": "server", "packets": 3, "speed": 2}, {"from": "server", "to": "db", "packets": 2, "speed": 2}],
        "counters": [{"label": "Latency", "value": "ms"}, {"label": "Throughput", "value": "req/s"}, {"label": "Availability", "value": "%"}]
      }
    },
    {
      "kind": "scene",
      "title": "Latency: how long one request takes",
      "body": "Latency is the time between sending a request and receiving its response, as seen by the one who is waiting. Strictly, some books split it: latency is the time a request spends waiting to be handled, and response time is everything the client sees — network travel, queueing, and processing. In system-design talk the words are often used interchangeably, so always say what you are measuring, and from where.",
      "keyIdea": "Say where you measure from — the phone, the balancer, or inside the server.",
      "scene": {
        "nodes": [
          {"id": "client", "type": "client", "x": 90, "y": 170, "label": "You", "sub": "sent at 0 ms"},
          {"id": "net", "type": "lb", "x": 300, "y": 170, "label": "Network", "sub": "travel + queue"},
          {"id": "server", "type": "server", "x": 510, "y": 170, "label": "Server", "sub": "processing"},
          {"id": "db", "type": "db", "x": 700, "y": 170, "label": "Database", "sub": "the work"}
        ],
        "flows": [{"from": "client", "to": "net", "packets": 3, "speed": 1.6}, {"from": "net", "to": "server", "packets": 3, "speed": 1.6}, {"from": "server", "to": "db", "packets": 2, "speed": 2}],
        "counters": [{"label": "Response time", "value": "network + queue + work"}, {"label": "Unit", "value": "milliseconds"}]
      }
    },
    {
      "kind": "scene",
      "title": "Throughput: how much gets done per second",
      "body": "Throughput is the amount of work a system completes per unit of time — requests per second, transactions per second, or megabytes per second. Think of a highway: latency is how long one car takes to drive from A to B; throughput is how many cars pass per hour. A system can have excellent throughput and still feel slow, if each single request takes too long.",
      "keyIdea": "Latency is one car's journey; throughput is how many cars pass per hour.",
      "scene": {
        "nodes": [
          {"id": "cars", "type": "client", "x": 90, "y": 170, "label": "Requests", "sub": "arriving"},
          {"id": "road", "type": "lb", "x": 300, "y": 170, "label": "Highway", "sub": "many lanes"},
          {"id": "server", "type": "server", "x": 510, "y": 170, "label": "Server", "sub": "completing work"},
          {"id": "done", "type": "db", "x": 700, "y": 170, "label": "Done", "sub": "per second"}
        ],
        "flows": [{"from": "cars", "to": "road", "packets": 5, "speed": 1.4}, {"from": "road", "to": "server", "packets": 5, "speed": 1.4}, {"from": "server", "to": "done", "packets": 4, "speed": 1.6}],
        "counters": [{"label": "Latency", "value": "time per car"}, {"label": "Throughput", "value": "cars per hour"}]
      }
    },
    {
      "kind": "scene",
      "title": "Why averages lie",
      "body": "Latency is never one number. Most requests are fast; a few are slow — a cache miss, a slow disk, a retry. An average hides those slow ones. So latency is measured as a distribution, with percentiles: sort all response times fastest to slowest, and the p-th percentile is the value below which that share of requests fall.",
      "keyIdea": "One number hides the slow requests. A distribution shows them.",
      "scene": {
        "nodes": [
          {"id": "fast", "type": "server", "x": 180, "y": 90, "label": "Most requests", "sub": "~40 ms"},
          {"id": "slow", "type": "server", "x": 180, "y": 250, "label": "A few requests", "sub": "950–1,200 ms"},
          {"id": "avg", "type": "lb", "x": 480, "y": 170, "label": "Average", "sub": "looks fine ✕"},
          {"id": "tail", "type": "db", "x": 700, "y": 170, "label": "The tail", "sub": "real users wait"}
        ],
        "flows": [{"from": "fast", "to": "avg", "packets": 4, "speed": 1.4}, {"from": "slow", "to": "avg", "packets": 2, "speed": 2.4}],
        "counters": [{"label": "Average", "value": "Hides the tail"}, {"label": "What users feel", "value": "The slow ones"}]
      }
    },
    {
      "kind": "scene",
      "title": "p50, p95, p99 — read the tail",
      "body": "Take 20 requests: 18 take about 40 ms, but two take 950 ms and 1,200 ms. The average is dragged up, but the percentiles tell the truth: p50 — the median — is 42 ms, the typical experience. p99 is 1,200 ms: 99% of requests are at least this fast, and 1% are slower. That 1% is the tail — and it is often your most active users who hit it.",
      "keyIdea": "p50 is typical. p99 is what your unluckiest users feel.",
      "scene": {
        "nodes": [
          {"id": "p50", "type": "server", "x": 180, "y": 90, "label": "p50 (median)", "sub": "42 ms"},
          {"id": "p95", "type": "server", "x": 180, "y": 250, "label": "p95", "sub": "950 ms"},
          {"id": "p99", "type": "db", "x": 480, "y": 170, "label": "p99", "sub": "1,200 ms"},
          {"id": "users", "type": "client", "x": 700, "y": 170, "label": "1% of users", "sub": "waiting 1.2 s"}
        ],
        "flows": [{"from": "p50", "to": "p99", "packets": 3, "speed": 1.8}, {"from": "p99", "to": "users", "packets": 2, "speed": 2.2}],
        "counters": [{"label": "p50", "value": "42 ms"}, {"label": "p99", "value": "1,200 ms"}, {"label": "Slower than p99", "value": "1 in 100"}]
      }
    },
    {
      "kind": "scene",
      "title": "Little's Law: the three numbers are linked",
      "body": "For any stable system, the three quantities are linked by Little's Law: L = λ × W. L is the average number of requests in the system, λ (lambda) is the arrival rate — the throughput — and W is the average time each request spends in the system. Example: 100 requests arrive per second, each takes 0.2 seconds, so on average 100 × 0.2 = 20 requests are in flight at any moment.",
      "keyIdea": "In flight = arrival rate × time in the system.",
      "scene": {
        "nodes": [
          {"id": "in", "type": "client", "x": 90, "y": 170, "label": "Arriving", "sub": "λ = 100 /s"},
          {"id": "sys", "type": "server", "x": 400, "y": 170, "label": "In the system", "sub": "W = 0.2 s"},
          {"id": "out", "type": "db", "x": 700, "y": 170, "label": "Leaving", "sub": "L = 20 in flight"}
        ],
        "flows": [{"from": "in", "to": "sys", "packets": 5, "speed": 1.4}, {"from": "sys", "to": "out", "packets": 4, "speed": 1.6}],
        "counters": [{"label": "λ (arrival rate)", "value": "100 /s"}, {"label": "W (time in system)", "value": "0.2 s"}, {"label": "L (in flight)", "value": "20"}]
      }
    },
    {
      "kind": "scene",
      "title": "Availability: what fraction of the time does it work?",
      "body": "Availability is the fraction of time — or of requests — for which a system is working and able to serve users correctly. It is usually quoted in nines: 99% is two nines, 99.9% is three. A target is not a wish; it is a downtime budget. Allowed downtime = (1 − availability) × the length of the window.",
      "keyIdea": "A percentage is a promise — and a budget for being down.",
      "scene": {
        "nodes": [
          {"id": "up", "type": "server", "x": 180, "y": 90, "label": "Up", "sub": "serving users"},
          {"id": "down", "type": "server", "x": 180, "y": 250, "label": "Down", "sub": "the budget", "down": true},
          {"id": "year", "type": "lb", "x": 480, "y": 170, "label": "One year", "sub": "8,760 hours"},
          {"id": "budget", "type": "db", "x": 700, "y": 170, "label": "Downtime budget", "sub": "(1 − target) × time"}
        ],
        "flows": [{"from": "up", "to": "year", "packets": 4, "speed": 1.4}, {"from": "down", "to": "year", "packets": 2, "speed": 2.2}],
        "counters": [{"label": "Year", "value": "8,760 h"}, {"label": "99.9% budget", "value": "8.76 h"}]
      }
    },
    {
      "kind": "scene",
      "title": "The nines table — each nine costs ten times less downtime",
      "body": "Here is the table to memorise. Over a 365-day year: 99% allows 3.65 days down; 99.9% allows 8.76 hours; 99.99% allows 52.6 minutes; 99.999% allows 5.26 minutes. Per 30-day month that is 7.2 hours, 43.2 minutes, 4.32 minutes, and 26 seconds. Each extra nine divides the allowance by ten — and the engineering to reach it costs far more than ten times as much.",
      "keyIdea": "Four nines is 52 minutes a year — one bad deploy can spend it.",
      "scene": {
        "nodes": [
          {"id": "n2", "type": "server", "x": 120, "y": 90, "label": "99%", "sub": "3.65 days / yr"},
          {"id": "n3", "type": "server", "x": 120, "y": 250, "label": "99.9%", "sub": "8.76 h / yr"},
          {"id": "n4", "type": "cache", "x": 420, "y": 90, "label": "99.99%", "sub": "52.6 min / yr"},
          {"id": "n5", "type": "db", "x": 420, "y": 250, "label": "99.999%", "sub": "5.26 min / yr"},
          {"id": "cost", "type": "lb", "x": 680, "y": 170, "label": "Cost", "sub": "rises much faster"}
        ],
        "flows": [{"from": "n2", "to": "n4", "packets": 3, "speed": 1.8}, {"from": "n3", "to": "n5", "packets": 3, "speed": 1.8}],
        "counters": [{"label": "99.9% / month", "value": "43.2 min"}, {"label": "99.99% / month", "value": "4.32 min"}]
      }
    },
    {
      "kind": "scene",
      "title": "Latency vs throughput: you cannot max both blindly",
      "body": "Pushing throughput past the saturation point makes latency spike, because requests queue up waiting for service. Batching and higher concurrency raise throughput but can add latency for a request that is waiting to be processed. So the design question is never 'make both numbers best' — it is which one this service must protect, and what the p99 budget for it is.",
      "keyIdea": "Past saturation, more throughput means worse latency — requests queue.",
      "scene": {
        "nodes": [
          {"id": "queue", "type": "lb", "x": 180, "y": 170, "label": "Queue", "sub": "requests waiting"},
          {"id": "server", "type": "server", "x": 480, "y": 170, "label": "Server", "sub": "saturated"},
          {"id": "slow", "type": "db", "x": 700, "y": 170, "label": "Latency", "sub": "spikes ↑"}
        ],
        "flows": [{"from": "queue", "to": "server", "packets": 5, "speed": 2.4}, {"from": "server", "to": "slow", "packets": 2, "speed": 2.2}],
        "counters": [{"label": "Throughput", "value": "Maxed"}, {"label": "Latency", "value": "Spiking"}]
      }
    },
    {
      "kind": "quiz",
      "title": "Quick check",
      "body": "A service promises 99.9% availability. How much downtime does that allow in a 365-day year?",
      "keyIdea": "0.1% of 8,760 hours — do the one-line maths.",
      "quiz": {
        "options": ["8.76 hours", "52.6 minutes", "3.65 days", "43.2 minutes a month — so about 8.76 hours a year"],
        "answer": 0,
        "explanation": "Allowed downtime = (1 − 0.999) × 8,760 hours = 8.76 hours a year. 43.2 minutes a month is the same budget measured over a 30-day month, not a different answer — but the question asked for the year, so 8.76 hours is the direct answer."
      }
    },
    {
      "kind": "recap",
      "title": "Recap — measure it, then design to it",
      "body": "Latency is how long one request takes; throughput is how many finish per second; availability is the fraction of time it works. Measure latency as percentiles, link the three with Little's Law, and turn any availability target into a downtime budget before you promise it.",
      "keyIdea": "Next lesson: DNS & CDN — how names resolve and why static content never touches your servers.",
      "scene": {
        "nodes": [
          {"id": "lat", "type": "server", "x": 120, "y": 90, "label": "Latency", "sub": "p50 / p99"},
          {"id": "thr", "type": "server", "x": 120, "y": 250, "label": "Throughput", "sub": "req / s"},
          {"id": "avail", "type": "db", "x": 420, "y": 170, "label": "Availability", "sub": "99.9% = 8.76 h"},
          {"id": "law", "type": "lb", "x": 680, "y": 170, "label": "Little's Law", "sub": "L = λ × W"}
        ],
        "flows": [{"from": "lat", "to": "avail", "packets": 3, "speed": 1.8}, {"from": "thr", "to": "law", "packets": 3, "speed": 1.8}],
        "counters": [{"label": "Numbers learned", "value": "3"}, {"label": "Formulas", "value": "2"}]
      }
    }
  ]
}
```

---

## Loading instructions (for delivery, only after the user approves System Design first)

1. Add Topics `t2-performance-scalability` and `t3-latency-numbers`
   under Milestone `m1-foundations` in
   `learning/fixtures/catalogue_seed.json`.
2. Add Lessons pk 3 and pk 4 with the `lesson_json` above (the whole
   JSON object per lesson), `sources` as listed, and
   `summary_key_points` as listed.
3. Re-run `python manage.py test learning` in
   `django-backend-starter/` and confirm the seed still loads
   (14 objects become 18: +2 topics, +2 lessons).
4. Do **not** create a Supabase project, deploy, or publish anything
   as part of loading — local SQLite seed only, as the outline states.
