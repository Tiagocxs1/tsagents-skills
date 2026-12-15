---
name: floating-profile-dock
description: Build a reusable fixed bottom profile/contact dock with a contextual slide-up panel, tabbed content, quick actions and responsive behaviour. Use when a website needs a persistent personal introduction, portfolio, CV, proposal, project case study or other compact information hub.
---

# Floating Profile Dock

## Purpose

A reusable website component pattern based on the interaction built for the Social CEO independent redesign. It combines a compact fixed bottom bar with an expandable contextual panel. The bar remains the navigation surface; the panel is the content surface.

This is a reusable pattern, not a Social CEO-branded widget. Never copy Tiago's personal details, contact links, CV, wording, brand assets or project-specific content into another project. All identity, destinations, labels, tabs and panel content must come from the current project's configuration.

## Canonical reference implementation

The first production implementation lives in:

- Repository: `Tiagocxs1/socialceo`
- Markup and interaction: `src/layouts/BaseLayout.astro`
- Styling: `src/styles/global.css`
- Interaction root IDs: `proposal-bar`, `proposal-backdrop`, `partnership-proposal`
- Tab attributes: `data-proposal-tab` and `data-proposal-pane`

Read the current files from GitHub before adapting. The source project may evolve; do not rely on copied snippets from old conversations.

## Component anatomy

1. **Fixed dock**
   - Optional avatar/logo, eyebrow/role, display name and short context.
   - A configurable tablist or set of contextual actions.
   - Optional quick-action links (email, phone, messaging, booking, social).
   - Optional primary destination such as portfolio or contact page.
2. **Backdrop**
   - Covers the page when the panel is open.
   - Clicking the backdrop closes the panel.
3. **Expandable panel**
   - Slides up from the bottom and sits above the dock.
   - Contains one pane per configured tab.
   - Has a clear close control.
   - Uses a bounded viewport height and internal scrolling.
4. **Interaction controller**
   - Opens the relevant pane when a tab is activated.
   - Keeps the dock itself visible and usable as the panel's tab navigation.
   - Supports close button, backdrop, Escape, arrow keys, Home/End and focus return.
   - Prevents background content from being accidentally interacted with while open.

## Behaviour and accessibility requirements

- Use semantic `nav`/tablist, `button`, `role="tab"`, `role="tabpanel"` and dialog semantics appropriately.
- Keep `aria-selected`, `aria-controls`, `aria-labelledby`, `aria-hidden`, `hidden` and roving `tabindex` in sync.
- Keyboard: Left/Right arrows, Home/End, Escape and a contained Tab sequence while modal panel is open.
- Return focus to the active tab when closing.
- Do not open the panel on initial page load.
- Avoid duplicate IDs; derive stable IDs from the component instance and tab keys.
- Ensure links and controls have visible focus states and accessible names.
- Respect reduced-motion preferences. Avoid unnecessary animation on mobile and low-powered devices.
- On mobile, account for safe-area insets, viewport height changes and browser UI. Keep controls large enough to tap.
- Panel content scrolls independently; page scrolling should not leak through while open.
- Test keyboard-only use, narrow mobile widths, zoom, long content, and touch interaction.

## Configuration contract

Before implementation, define a project-specific configuration object with:

- identity: avatar/logo URL, alt text, eyebrow, display name, secondary line
- tabs: stable key, visible label, pane title and content slot/component
- actions: label, icon, URL, target and rel
- primary link: label and URL
- appearance: theme/tokens, dock position, panel max height, breakpoint
- behaviour: initial tab, close-on-navigation policy, motion preference

Do not hardcode personal profile details or assume every project needs a CV. Tabs are data-driven: a project might use About, Services, Case study, Pricing, Contact, Downloads or any other relevant content.

## Implementation guidance

- Prefer a framework-native component (Astro component, React component, Vue component, etc.) matching the host project. Do not introduce a new framework or dependency solely for this dock.
- Separate markup, styles and interaction logic. Scope CSS under a unique component root to prevent collisions.
- Use native HTML and small vanilla JavaScript when the project does not need a framework-specific state layer.
- Use CSS transforms/opacity for panel motion; avoid layout-thrashing animation.
- Keep the dock compact on desktop and reflow it deliberately on mobile. Do not simply scale down desktop controls.
- Use CSS custom properties for colour, spacing, radius, shadow, typography and z-index.
- Ensure the dock does not cover essential page controls, cookie notices, chat widgets or mobile navigation. Add page padding or contextual offsets where required.
- Make external links secure with appropriate `rel`; do not invent URLs.
- Do not add tracking, analytics, third-party scripts or remote dependencies unless explicitly required.

## Adaptation workflow

1. Read the host project's `AGENTS.md`, design system and visual/UI skills first.
2. Inspect the canonical Social CEO reference files listed above.
3. Identify the host stack, design tokens, existing global overlays, sticky controls and mobile navigation.
4. Agree on the purpose and content of each tab from verified project information.
5. Implement the dock as an isolated component, with configurable content and no Social CEO/Tiago-specific copy or links.
6. Check responsive layout, z-index conflicts, keyboard operation, focus handling, reduced motion and long content.
7. Run the host project's build, lint and available accessibility checks.
8. Review the deployed or real browser preview at desktop and mobile sizes. Report anything not actually tested.

## Anti-patterns

- Do not paste the full Social CEO profile panel into another client's site.
- Do not treat the dock as a generic chatbot or floating action button.
- Do not make the whole bar a single ambiguous click target.
- Do not hide essential navigation behind hover-only interactions.
- Do not trap focus incorrectly or leave focus lost after closing.
- Do not use fixed heights that clip long content.
- Do not add a dependency for a simple interaction.
- Do not claim accessibility or mobile verification without testing.

## Original feature set to preserve when appropriate

The Social CEO reference demonstrates:
- a persistent bottom dock with profile identity;
- three contextual tabs (About me, Partnership letter, About this project);
- separate WhatsApp/email quick actions and a portfolio destination;
- an expandable panel with backdrop;
- active-tab switching without losing the dock;
- close button, outside click and Escape;
- arrow-key/Home/End tab navigation;
- focus management and keyboard focus containment;
- responsive styling and a mobile layout.

Treat these as a reference feature set, not mandatory content. Keep only what makes sense for the receiving project.
