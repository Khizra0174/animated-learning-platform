import { expect, test } from '../src/fixtures';

/**
 * Lesson 1 player smoke tests — run against the static frontend
 * (frontend/index.html served on FRONTEND_URL, default :8080).
 * Every test below uses only selectors that exist in the prototype HTML.
 */

test('loads Lesson 1 on step 1 @smoke', async ({ lessonPlayer }) => {
  await lessonPlayer.goto();
  await expect(lessonPlayer.page, 'page title should name the lesson').toHaveTitle(
    /How a Request Travels/,
  );
  await expect(lessonPlayer.stepTitle).toHaveText('One request, one journey');
  await expect(lessonPlayer.backButton, 'Back should be disabled on step 1').toBeDisabled();
});

test('Next advances steps 1 → 2 @smoke', async ({ lessonPlayer }) => {
  await lessonPlayer.goto();
  await lessonPlayer.next();
  await expect(lessonPlayer.stepLabel).toHaveText('Step 2 of 11');
  await expect(lessonPlayer.stepTitle).toHaveText('The client sends a request');
  await expect(lessonPlayer.backButton, 'Back should be enabled after step 1').toBeEnabled();
});

test('step dots navigate directly to a step @smoke', async ({ lessonPlayer }) => {
  await lessonPlayer.goto();
  await lessonPlayer.goToStep(5);
  await expect(lessonPlayer.stepTitle).toHaveText('Cache hit — the fast path');
  await lessonPlayer.goToStep(3);
  await expect(lessonPlayer.stepTitle).toHaveText('The load balancer picks a server');
});

test('quiz step answers correctly and shows the explanation @smoke', async ({
  lessonPlayer,
}) => {
  await lessonPlayer.goto();
  await lessonPlayer.goToQuizStep();
  await expect(lessonPlayer.stepTitle).toHaveText('Quick check');
  await lessonPlayer.answerQuizCorrectly();
  await expect(
    lessonPlayer.page.locator('#quizBox .opt.correct'),
    'the correct option should highlight green',
  ).toHaveCount(1);
  await expect(lessonPlayer.quizExplanation).toContainText('never touched');
});

test('cache slider changes DB reads live @smoke', async ({ lessonPlayer }) => {
  await lessonPlayer.goto();
  await lessonPlayer.goToCacheStep();
  // Default: 80% hit rate → 200 of 1,000 req/s reach the database.
  await expect(lessonPlayer.dbReads).toHaveText('200');
  await lessonPlayer.setHitRate(95);
  await expect(lessonPlayer.dbReads).toHaveText('50');
  await lessonPlayer.setHitRate(50);
  await expect(lessonPlayer.dbReads).toHaveText('500');
});

test('pause button toggles Pause / Play @smoke', async ({ lessonPlayer }) => {
  await lessonPlayer.goto();
  await expect(lessonPlayer.pauseButton).toHaveText('Pause');
  await lessonPlayer.togglePause();
  await expect(lessonPlayer.pauseButton).toHaveText('Play');
  await lessonPlayer.togglePause();
  await expect(lessonPlayer.pauseButton).toHaveText('Pause');
});
