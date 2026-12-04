import { defineConfig, devices } from '@playwright/test';
import dotenv from 'dotenv';

// Loads .env when present (FRONTEND_URL / API_URL); defaults below apply
// when it is absent. Never commit a real .env — see .env.example.
dotenv.config();

const FRONTEND_URL = process.env.FRONTEND_URL ?? 'http://localhost:8080';
const API_URL = process.env.API_URL ?? 'http://localhost:8000';

export default defineConfig({
  testDir: './tests',
  fullyParallel: false,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 2 : 1,
  timeout: 60_000,
  expect: { timeout: 10_000 },
  reporter: [
    ['list'],
    ['html', { open: 'never', outputFolder: 'playwright-report' }],
  ],
  use: {
    baseURL: FRONTEND_URL,
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    actionTimeout: 15_000,
    navigationTimeout: 30_000,
  },
  projects: [
    {
      // Default project: the lesson-player smoke tests. `npm test` runs
      // only this project, so the API tests never block the player suite
      // when the backend is not running.
      name: 'chromium',
      testMatch: /lesson-player\.spec\.ts/,
      use: { ...devices['Desktop Chrome'] },
    },
    {
      // API smoke tests — run explicitly:
      //   npx playwright test --project=api
      //   npx playwright test tests/api.spec.ts
      name: 'api',
      testMatch: /api\.spec\.ts/,
      use: { baseURL: API_URL },
    },
  ],
});
