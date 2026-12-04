import { expect, test } from '@playwright/test';

/**
 * Backend catalogue smoke test — runs in the separate `api` project only.
 * `npm test` (chromium project) never runs this file, so the player suite
 * is not blocked when the backend is not running. Run explicitly:
 *
 *   npx playwright test --project=api
 *   npx playwright test tests/api.spec.ts
 *
 * Requires the Django backend running on API_URL (default :8000), with the
 * seed loaded (14 objects: 2 domains, 4 specializations, 2 courses,
 * 2 milestones, 2 topics, 2 lessons).
 *
 * NOTE: the catalogue endpoint is paginated by DRF, so the body is
 * `{ count, next, previous, results: [...] }` — unwrap `results` first.
 */
test('GET /api/v1/catalogue/ returns the domain hierarchy @api', async ({ request }) => {
  const response = await request.get('/api/v1/catalogue/');
  expect(response.status(), 'catalogue should return 200').toBe(200);
  const body = await response.json();
  expect(body.count, 'seed should hold 2 domains').toBeGreaterThanOrEqual(2);
  const domains = body.results;
  expect(Array.isArray(domains), 'catalogue results should be a list of domains').toBe(true);
  expect(domains.length, 'seed should hold 2 domains').toBeGreaterThanOrEqual(2);
  const slugs = domains.map((d: { slug: string }) => d.slug);
  expect(slugs, 'Technology domain should be present').toContain('technology');
  const technology = domains.find((d: { slug: string }) => d.slug === 'technology');
  expect(technology.specializations, 'domain should carry specializations').toBeDefined();
  expect(Array.isArray(technology.specializations)).toBe(true);
});

test('GET /api/v1/lessons/how-a-request-travels/ returns Lesson 1 @api', async ({
  request,
}) => {
  const response = await request.get('/api/v1/lessons/how-a-request-travels/');
  expect(response.status(), 'lesson detail should return 200').toBe(200);
  const lesson = await response.json();
  expect(lesson.slug).toBe('how-a-request-travels');
});
