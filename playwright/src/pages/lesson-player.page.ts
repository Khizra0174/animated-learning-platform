import { expect, type Locator, type Page } from '@playwright/test';

/**
 * Lesson 1 player — "How a Request Travels" (frontend/index.html).
 *
 * Official Playwright pattern: the page object receives the real `page`
 * via its constructor; specs never touch raw selectors.
 *
 * All selectors below exist in the prototype HTML — no invented ids:
 *   #nextBtn / #backBtn / #pauseBtn (buttons), #stepLabel, #stepTitle,
 *   #dots button (step dots), #hitRate (cache slider), #dbReads,
 *   #quizBox .opt (quiz option buttons), .explain (quiz explanation).
 * Step numbering is 1-based: step 1 = "One request, one journey",
 * step 5 = "Cache hit — the fast path" (slider lives here),
 * step 10 = "Quick check" (quiz), step 11 = recap.
 */
export class LessonPlayerPage {
  readonly nextButton: Locator;
  readonly backButton: Locator;
  readonly pauseButton: Locator;
  readonly stepLabel: Locator;
  readonly stepTitle: Locator;
  readonly dots: Locator;
  readonly hitRateSlider: Locator;
  readonly dbReads: Locator;
  readonly quizOptions: Locator;
  readonly quizExplanation: Locator;

  constructor(readonly page: Page) {
    this.nextButton = page.locator('#nextBtn');
    this.backButton = page.locator('#backBtn');
    this.pauseButton = page.locator('#pauseBtn');
    this.stepLabel = page.locator('#stepLabel');
    this.stepTitle = page.locator('#stepTitle');
    this.dots = page.locator('#dots button');
    this.hitRateSlider = page.locator('#hitRate');
    this.dbReads = page.locator('#dbReads');
    this.quizOptions = page.locator('#quizBox .opt');
    this.quizExplanation = page.locator('#quizBox .explain');
  }

  async goto(): Promise<void> {
    await this.page.goto('/');
    await expect(this.stepLabel, 'player should load on step 1').toHaveText('Step 1 of 11');
  }

  async next(): Promise<void> {
    await this.nextButton.click();
  }

  async back(): Promise<void> {
    await this.backButton.click();
  }

  /** Click a step dot (1-based). */
  async goToStep(n: number): Promise<void> {
    await this.dots.nth(n - 1).click();
    await expect(this.stepLabel).toHaveText(`Step ${n} of 11`);
  }

  /** Step 5 — the cache-hit playground, where the slider lives. */
  async goToCacheStep(): Promise<void> {
    await this.goToStep(5);
    await expect(this.hitRateSlider, 'cache slider should be visible on step 5').toBeVisible();
  }

  /** Step 10 — the quiz. */
  async goToQuizStep(): Promise<void> {
    await this.goToStep(10);
    await expect(this.quizOptions.first(), 'quiz options should be visible').toBeVisible();
  }

  /** The correct answer is "The database" (first option, answer index 0). */
  async answerQuizCorrectly(): Promise<void> {
    await this.page.getByRole('button', { name: 'The database' }).click();
    await expect(this.quizExplanation, 'quiz should explain the answer').toBeVisible();
  }

  /** Drag the cache hit-rate slider; DB reads update live (1000 req/s). */
  async setHitRate(percent: number): Promise<void> {
    await this.hitRateSlider.fill(String(percent));
  }

  async dbReadsText(): Promise<string> {
    return (await this.dbReads.textContent())?.trim() ?? '';
  }

  async togglePause(): Promise<void> {
    await this.pauseButton.click();
  }
}
