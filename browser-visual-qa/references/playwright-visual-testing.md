# Playwright Visual and Interaction Testing

## Official references

- Playwright Test: https://playwright.dev/docs/intro
- Visual comparisons: https://playwright.dev/docs/test-snapshots
- Screenshots: https://playwright.dev/docs/screenshots
- Emulation: https://playwright.dev/docs/emulation
- Trace Viewer: https://playwright.dev/docs/trace-viewer
- Accessibility testing: https://playwright.dev/docs/accessibility-testing

Playwright is open-source and supports Chromium, Firefox and WebKit. Confirm browser availability and the project's supported browser matrix before running all engines.

## Minimal visual test

~~~ts
import { test, expect } from '@playwright/test';

test('marketing page renders at mobile width', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(process.env.PREVIEW_URL ?? 'http://127.0.0.1:3000');

  await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  await expect(page).toHaveScreenshot('home-mobile.png', {
    fullPage: true,
    animations: 'disabled',
  });
});
~~~

## Minimal interaction test

~~~ts
import { test, expect } from '@playwright/test';

test('primary navigation opens and reaches the contact page', async ({ page }) => {
  await page.goto(process.env.PREVIEW_URL ?? 'http://127.0.0.1:3000');

  await page.getByRole('button', { name: /menu/i }).click();
  await expect(page.getByRole('navigation')).toBeVisible();
  await page.getByRole('link', { name: /contact/i }).click();
  await expect(page).toHaveURL(/contact/);
});
~~~

Adapt role names and selectors to the real interface; prefer accessible roles and labels over brittle CSS selectors.

## Repeatable run

~~~bash
npx playwright test
npx playwright test --project=chromium
npx playwright test --update-snapshots
npx playwright show-report
~~~

Only run update-snapshots after reviewing the visual difference and confirming the change is intentional. Never update all snapshots simply to make CI green.

## Configuration guidance

- Pin @playwright/test to the project's chosen version and commit the lockfile only when setup is authorized.
- Install only required browsers. CI can use the official Playwright container/image where appropriate; keep its version aligned with the package.
- Use baseURL, deterministic test data and isolated contexts.
- Capture traces on retry/failure, not on every passing test unless justified.
- Configure retries only for known infrastructure flakiness; retries must not conceal nondeterministic product behavior.
- Use per-project snapshots for materially different browser/OS renderings.
- Set colorScheme, locale, viewport, timezone and reduced-motion preferences explicitly when relevant.
- Block or stub unstable third-party analytics/ads in test environments; do not hide application requests or failures.
- Do not run destructive tests against production.

## Example Playwright configuration

~~~ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests/e2e',
  fullyParallel: true,
  forbidOnly: Boolean(process.env.CI),
  retries: process.env.CI ? 1 : 0,
  reporter: [['html', { open: 'never' }]],
  use: {
    baseURL: process.env.PREVIEW_URL ?? 'http://127.0.0.1:3000',
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'mobile-chromium', use: { ...devices['Pixel 7'] } },
  ],
});
~~~

This is a starting example, not a universal configuration. Match CI resources, supported browsers and actual project scripts.

## Failure triage

1. Re-run a failing test once in the same environment.
2. Inspect trace, screenshot, console and network evidence.
3. Determine whether failure is a product defect, stale baseline, browser/environment mismatch, race or external dependency.
4. Fix the product or test determinism; do not hide failures by increasing timeouts indiscriminately.
5. Re-run the scenario and adjacent regression tests.
6. Update a baseline only for a reviewed, intentional visual change.
