---
name: browser-visual-qa
description: Reproducible browser QA for websites and web applications using Playwright, screenshots, visual regression and interaction tests. Use for frontend validation, responsive checks, pre-release verification and regression diagnosis.
---

# Browser Visual QA

## Mission

Verify the rendered product in a real browser, not only source code or a successful build. Catch broken layouts, interaction failures, responsive regressions, console errors and visual drift with reproducible evidence.

This skill complements unit tests, accessibility audits, Lighthouse, Chrome DevTools and human review. It does not certify security or guarantee visual perfection.

## When to activate

- New website, landing page, e-commerce flow or substantial frontend change.
- Responsive/layout, navigation, form, modal, gallery, carousel or motion changes.
- Bug reports that cannot be validated from source alone.
- Pre-release and post-fix regression checks.

For a tiny text-only change, use a proportionate smoke test instead of the full suite.

## Preconditions and safety

1. Identify the exact local preview or authorized staging URL, commit and environment.
2. Check whether Playwright is already configured. Reuse the existing version, fixtures, browser install and scripts.
3. If absent, propose the smallest safe setup. Do not silently add dependencies, change lockfiles or install browsers into a production runtime.
4. Use synthetic test accounts/data. Do not attach personal browser profiles, cookies or saved passwords.
5. Never submit payments, publish content, send real messages, alter account settings or perform destructive actions during tests without specific authorization.
6. Keep screenshots, traces and reports in the private project workspace; never commit client screenshots, account data or production traces to this public skills repository.

## Execution workflow

1. **Define coverage:** critical routes, user journeys, roles, viewport sizes, browsers and known risks.
2. **Establish baseline:** record commit, URL, browser/version, viewport, device scale factor, locale, color scheme, reduced-motion preference and test data.
3. **Run functional checks:** navigation, links, menus, forms, validation, loading/success/error states, dialogs, tabs, filters, search and checkout up to—but not including—real payment.
4. **Run responsive checks:** at minimum mobile and desktop; add tablet when layout changes or the product requires it. Check horizontal overflow, clipped text, sticky elements, touch targets and keyboard focus.
5. **Run visual checks:** capture stable page/element screenshots; compare against an approved baseline in the same environment.
   - **Examine every relevant capture directly:** open the actual screenshot at readable size and review composition, hierarchy, typography, crop, clipping, contrast, spacing, branding, CTA visibility and responsive behavior. A screenshot that was saved but never opened/reviewed is not visual QA evidence.
   - **Verify visible copy independently:** compare screenshot-visible text with the approved copy and, for web pages, the DOM/accessibility tree. Use OCR as an additional check for rasterized or visually rendered text when an appropriate OCR tool is available; correct OCR ambiguities by checking the original pixels. Record OCR as NOT_VERIFIED when unavailable or inapplicable—never imply it ran.
   - For motion, capture and inspect start/middle/end states plus forward/reverse scroll and reduced-motion behavior. Re-capture after each visual fix and review the updated output, not an earlier preview.
6. **Inspect runtime:** console errors, failed network requests, uncaught exceptions, hydration warnings, missing assets, layout shifts and unexpected external calls.
7. **Inspect motion:** normal/fast/reverse scroll, resize, touch, reduced motion, route changes and unmount cleanup where relevant.
8. **Fix confirmed defects:** prioritize user-visible breakage, accessibility and conversion blockers; distinguish defects from intentional design changes.
9. **Repeat:** rerun failed tests and relevant regression coverage; update baselines only after a human-reviewed intentional change.
10. **Report evidence:** PASS/FAIL/NOT_VERIFIED per scenario, test command, commit, URL, environment, screenshots/trace path, defect and retest result.

## Visual baseline rules

- Baselines must be created from an approved, known-good rendering—not from a broken current build.
- Keep browser, OS/CI image, fonts, viewport, device scale factor, locale and color scheme consistent.
- Wait for fonts and meaningful images; disable only nondeterministic animations, not the layout behavior being tested.
- Mask genuinely dynamic regions narrowly. Never mask large sections to hide layout regressions.
- Use a small pixel threshold only for known rendering noise; do not loosen thresholds until failures disappear.
- Review diffs visually. A changed screenshot is evidence of change, not proof of a defect.
- Store baselines alongside tests only when they are generic project fixtures; customer-specific evidence belongs in private project storage.

## Status vocabulary

- PASS: scenario ran and met its explicit assertions.
- FAIL: scenario ran and a confirmed defect remains.
- NOT_VERIFIED: unavailable browser, environment, permission, data or tool.
- N/A: scenario does not apply, with reason.

Never mark a test PASS because Playwright is installed, a build succeeded or a screenshot exists.

## Completion criteria

- Critical user journeys pass in the supported viewport(s).
- No unexplained console errors, failed critical requests or broken assets remain.
- Visual differences are reviewed and classified.
- Accessibility-critical flows have keyboard/focus and automated checks.
- Confirmed in-scope issues are fixed and retested.
- Remaining limitations and untested areas are explicit.
- Evidence is reproducible and stored privately.

## References

- [Playwright visual comparisons](./references/playwright-visual-testing.md)
- [Website Build Workflow](../website-build-workflow/SKILL.md)
- [Visual Quality Review](../visual-quality-review/SKILL.md)
- [Chrome Modern Web Tooling](../website-build-workflow/references/chrome-modern-web-tooling.md)
