# Playwright E2E tests for the animated learning platform.
# Browsers are pre-installed in the base image — do not install them again.
FROM mcr.microsoft.com/playwright:v1.55.1-jammy

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm ci

COPY . .

# FRONTEND_URL / API_URL are supplied at run time (see docker-compose.yml,
# which points them at the frontend and backend services).
CMD ["npx", "playwright", "test", "--project=chromium"]
