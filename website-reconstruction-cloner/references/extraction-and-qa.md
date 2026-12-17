# Extraction and visual QA reference

This reference describes a repeatable evidence pipeline. It is deliberately independent of a single framework; the target project decides how routes and components are implemented.

## 1. Page discovery

1. Fetch `/robots.txt` and `/sitemap.xml` using a bounded HTTP client.
2. Parse sitemap indexes with a small child-sitemap cap.
3. Load the start page in Playwright and inspect same-origin links in the navigation, header, footer and main content.
4. Normalize hostnames and URLs; remove tracking parameters, fragments and duplicate trailing slashes. Preserve query parameters only when they materially change the page state.
5. Exclude binary files and routes that trigger external actions.
6. Keep the crawl within the authorized origin and configured page/depth cap.

Do not crawl every URL just because the sitemap is large. Use a route manifest with `url`, `route`, discovery source, inclusion status and exclusion reason.

## 2. Capture the same page across viewports

A useful baseline is:
- phone: 390 × 844 CSS px;
- tablet: 768 × 1024 CSS px;
- desktop: 1440 × 900 CSS px.

Use one browser context per viewport and a single page at a time on constrained machines. For a consistent capture:
1. Navigate with a timeout and explicit fallback from `networkidle` to `domcontentloaded` where long polling prevents idle.
2. Wait for `document.fonts.ready` if available.
3. Allow layout to settle; record the timestamp and viewport.
4. Scroll through the page to trigger lazy assets and reveal sections.
5. Capture a full-page screenshot and viewport screenshots for important sections.
6. Capture alternate states separately; never overwrite the default-state evidence.

Avoid injecting code that changes the source page's layout before measuring it. Animation freezing is permitted only for a separate static comparison capture; preserve the original motion behavior in a different evidence record.

## 3. Extract a compact, auditable page specification

Capture only what helps reconstruct the experience:
- section names/order and DOM selectors;
- bounding boxes and parent/container geometry;
- computed typography: font family, weight, size, line height, letter spacing, text transform and wrapping;
- layout: display, position, grid/flex structure, columns, gap, padding, margin, alignment and z-index;
- visual values: color, background, borders, radius, shadows, opacity and transforms;
- responsive differences and breakpoint behavior;
- interactions: trigger, before-state, after-state and transition characteristics;
- assets: original URL, observed type, dimensions, aspect ratio, alt text, crop, loading mode and rights status.

Do not save massive raw DOM dumps by default. Keep a small summary and preserve the underlying evidence only when it is required to explain a decision.

### Asset handling

Inventory:
- image `src`, `currentSrc`, `srcset`, natural dimensions, `object-fit` and `object-position`;
- CSS background images, overlays and layered foreground images;
- SVG markup and references to symbols, masks, filters and gradients;
- video source, poster, aspect ratio, autoplay/mute/loop and controls;
- loaded fonts and actual weights.

Download an asset only when the requester has rights to reuse it. Verify MIME type, response status and dimensions after download; the URL extension is not proof of the file format. Keep the source URL, final local path and attribution/license status together. When rights are unknown, use an original or licensed substitute and record the replacement.

## 4. Interaction inspection

For each visible interactive control, record:
- locator/selector and accessible name;
- trigger type: click, hover, keyboard, scroll, touch or time;
- visible state before and after;
- navigation destination or state change;
- behavior at phone, tablet and desktop widths.

Inspect menus, dropdowns, tabs, accordions, carousels, sticky headers, anchor scrolling and hover/focus behavior. Do not submit forms, initiate purchases, create accounts, delete content or perform another external side effect during reconnaissance.

A page that changes while scrolling must be inspected with actual wheel/touch behavior. A click-based imitation is not equivalent to a scroll-linked scene.

## 5. Build evidence before code

Create a page brief with:
- route and page title;
- sections in order;
- shared components;
- measurements and tokens;
- content and asset mapping;
- interactions and responsive changes;
- screenshot references;
- unverified observations and gaps.

Use the existing app's framework and conventions. Do not force the reference project's Next.js/Tailwind stack onto an Astro, WordPress, Vue, Svelte or other target unless migration was requested.

## 6. Visual regression loop

Capture origin and reconstruction at the same viewport, route, scroll position and state. Ensure fonts and images are loaded on both sides.

Recommended review order:
1. compare full-page screenshots to locate the largest mismatch;
2. inspect the affected section at full resolution;
3. compare layout geometry and font metrics;
4. compare crop, layering, color, borders and shadows;
5. verify motion and alternate states independently.

A pixel-diff library such as `pixelmatch` can provide a reproducible metric, but the score is only meaningful when viewport, device scale factor, fonts, animation state and capture conditions match. Record the exact tool, version, threshold and settings. Do not equate a score with accessibility, functionality or legal compliance.

## 7. Completion gates

A route is not complete merely because it renders. Confirm:
- no missing required sections;
- no missing or broken assets;
- no horizontal overflow;
- responsive layouts work at the agreed widths;
- visible controls work and have accessible names;
- keyboard focus is visible;
- no runtime errors;
- internal routes resolve;
- project typecheck/lint/test/build passes.

Compare again after each significant visual correction. Report exact remaining differences; do not label unchecked work pixel-perfect.
