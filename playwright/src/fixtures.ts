import { test as base } from '@playwright/test';
import { LessonPlayerPage } from '@/pages/lesson-player.page';

/**
 * Fixture composition (official Playwright pattern):
 * specs import { test, expect } from here — never from '@playwright/test'
 * directly — and destructure only the page objects they need.
 * Each page object receives the real `page` via its constructor.
 */
type AppFixtures = {
  lessonPlayer: LessonPlayerPage;
};

export const test = base.extend<AppFixtures>({
  lessonPlayer: async ({ page }, use) => {
    await use(new LessonPlayerPage(page));
  },
});

export { expect } from '@playwright/test';
