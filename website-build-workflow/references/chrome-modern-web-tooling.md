# Chrome Modern Web Tooling — guidance, modernization and browser verification

**Status:** reference adopted by the TS Digitais Website Build Workflow  
**Last checked:** 2026-12-06  
**Policy:** use free/open-source upstream tooling where it fits; never install it as a production dependency merely to satisfy this workflow.

This reference integrates two complementary projects from Chrome for Developers:

1. **Modern Web Guidance** provides expert-curated web-platform guidance to coding agents, including modern browser APIs, CSS, HTML, JavaScript, accessibility, Core Web Vitals, security and Web AI.
2. **Chrome DevTools for agents** provides live-browser inspection, interaction, debugging, emulation and verification through MCP, CLI and agent skills.

They are engineering aids, not substitutes for project tests, independent audits, human review, or the remediation cycle in `SKILL.md`.

## 1. Official upstreams

- Modern Web Guidance overview: https://developer.chrome.com/docs/modern-web-guidance
- Getting started and install options: https://developer.chrome.com/docs/modern-web-guidance/get-started
- Guide catalog: https://developer.chrome.com/docs/modern-web-guidance/explore-guides
- Modernization workflow and scanner limitations: https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow
- Official repository: https://github.com/GoogleChrome/modern-web-guidance
- Chrome DevTools for agents: https://developer.chrome.com/docs/devtools/agents
- DevTools setup: https://developer.chrome.com/docs/devtools/agents/get-started
- DevTools configuration: https://developer.chrome.com/docs/devtools/agents/get-started/configuration
- Official DevTools MCP repository: https://github.com/ChromeDevTools/chrome-devtools-mcp

Recheck upstream instructions, compatibility, package names and terms before each installation. Do not assume the latest upstream release is compatible with every agent runtime.

## 2. Modern Web Guidance — when and how to use

### Mandatory consultation triggers

Consult the relevant guide before implementing or changing browser-platform features where modern support, browser compatibility, accessibility or performance materially affects the solution. Examples:

- semantic HTML, forms, dialogs, popovers and other UI behaviors;
- CSS layout, container queries, view/scroll-driven animations and transitions;
- JavaScript/browser APIs, storage, workers and navigation;
- accessibility behaviors and native browser controls;
- Core Web Vitals and platform-level performance;
- Web AI or newer browser capabilities;
- replacing legacy polyfills, DOM utilities or custom code with native platform features.

For substantial website builds, consult the catalog during architecture and implementation, not only after code is written. Retrieve only guides relevant to the selected stack and feature; do not load the entire catalog indiscriminately.

### CLI

The upstream-recommended install flow is:

```bash
npx modern-web-guidance@latest install
```

The CLI installation adds the skills to a compatible coding-agent environment and enables automatic updates according to upstream documentation. Do not install it into a client application's runtime dependencies unless there is a documented project-specific reason and explicit approval.

For an ephemeral lookup, the upstream CLI supports:

```bash
# Search for a relevant guide
npx modern-web-guidance@latest search "accessible dialog modal backdrop"

# Retrieve a guide by its returned ID
npx modern-web-guidance@latest retrieve "GUIDE_ID"
```

Use the actual guide ID returned by search; never invent IDs. For OpenAI Codex, follow the current upstream installation instructions rather than assuming that a plugin is already present.

### Legacy modernization scan

Use `legacy-scan` only for a broad request to audit or modernize legacy web patterns across a codebase or directory. Do not run it as a substitute for investigating a specifically named component, bug or feature; use a targeted guide lookup for those tasks.

```bash
npx -y modern-web-guidance@latest legacy-scan <path> --json
```

Required procedure:

1. Run the scan against the agreed frontend paths; exclude generated output, vendored dependencies, build artifacts and irrelevant files where supported.
2. Read the structured findings and each rule's `keepWhen` / `dropWhen` guidance.
3. Inspect surrounding code and architecture. Discard intentional fallbacks, compatibility layers, `@supports` branches, vendor code and false matches with evidence.
4. Retrieve the guide for each verified finding.
5. Plan and implement safe, in-scope improvements on the authorized working branch. Preserve necessary fallbacks and supported browser targets.
6. Run relevant unit, integration, build and browser regressions.
7. Re-run the scanner against the changed scope and record before/after evidence.

**Coverage limitation:** the scanner detects only a curated subset of the guidance catalog (upstream describes approximately 20% of the guides as currently having deterministic legacy rules). A clean scan is not proof that the codebase is modern, compatible, accessible or secure. The upstream modernization article states that CI/CD integration is still in development; do not claim this scan runs automatically in CI unless the project has explicitly implemented and tested its own integration.

Do not perform broad automated rewrites without reviewing the findings and preserving intended behavior.

## 3. Chrome DevTools for agents — live browser verification

Use Chrome DevTools for agents when the project has a browser-rendered interface and the agent runtime provides the MCP server, CLI or equivalent verified integration. It is especially valuable for substantial frontend work, interactions, responsive behavior, regressions, visual effects and performance investigation.

Capabilities documented upstream include:

- navigating and interacting with a live Chrome browser;
- emulating viewports, user experiences and geolocation;
- inspecting and debugging pages in a live session;
- Lighthouse-backed accessibility, SEO and performance checks;
- performance traces and memory-leak investigation;
- inspecting Chrome extensions and WebMCP tools.

It complements Playwright, not replaces it. Playwright remains useful for deterministic automated E2E and repeatable CI. DevTools is useful for interactive inspection, diagnosing what is happening in a real browser and investigating runtime behavior. Use both when risk and project scope justify it.

### Codex setup example

The official Chrome documentation currently provides this Codex MCP command:

```bash
codex mcp add chrome-devtools -- npx chrome-devtools-mcp@latest
```

For other agents, follow the current official repository setup. Do not write a guessed MCP configuration or claim the server is connected without a successful handshake and a real browser operation. The upstream setup currently lists Node.js (latest LTS), npm and current stable Chrome as prerequisites.

### Mandatory browser QA when available

On a local preview or authorized staging environment:

1. Open the exact preview URL and record browser/version, viewport and environment.
2. Check desktop, tablet and mobile layouts; include zoom where relevant.
3. Exercise critical real-user flows: navigation, menus, forms, validation, success/error states, dialogs/popovers, search, conversion and authenticated flows with synthetic accounts.
4. Check keyboard navigation, focus visibility, semantics and accessible interaction states. Combine browser inspection with automated axe/WCAG checks and human review.
5. Inspect console errors, failed requests, uncaught exceptions, hydration issues, layout shifts and unexpected third-party activity.
6. Capture performance traces or Lighthouse audits where applicable; distinguish lab measurements from field data such as CrUX.
7. Inspect animation at normal/fast/reverse scroll, resize, touch and `prefers-reduced-motion`.
8. Fix confirmed, authorized defects; repeat the same interactions and relevant audits; preserve before/after evidence.

Do not claim DevTools QA was performed when the MCP/CLI was unavailable, disconnected, or did not access the project's actual preview.

## 4. Browser and account security — mandatory

Chrome DevTools for agents can expose browser content to the connected coding agent and can interact with pages using the browser's permissions. Treat it as a powerful automation surface, not a read-only screenshot tool.

- Prefer a dedicated, clean Chrome profile or isolated test browser with no personal or client sessions.
- Never attach the user's everyday Chrome profile, saved passwords, cookies, personal tabs or authenticated business sessions merely to test a website.
- Use staging/preview URLs and synthetic accounts/data. Restrict work to the approved host and task.
- Do not submit real customer data, trigger payments, publish content, send messages, change DNS, change account settings or execute destructive actions without specific authorization.
- Do not navigate to unrelated sensitive pages or expose secrets in screenshots, traces, console logs or reports.
- Disconnect the browser integration when it is no longer needed; do not persist browser state or cookies in Git, artifacts or logs.
- If the environment cannot provide adequate isolation, do not connect the agent to an authenticated browser. Use a disposable test browser or Playwright with synthetic data instead.

Security reference: https://developer.chrome.com/docs/devtools/agents/get-started

## 5. Fallbacks and evidence

If either upstream tool is unavailable:

- For guidance, consult the official documentation and MDN/Baseline compatibility data; record the specific sources and date checked.
- For deterministic browser tests, use Playwright if the project already supports it or can add it safely.
- For accessibility, use axe-core/Pa11y plus keyboard and human review.
- For performance, use Lighthouse/PageSpeed Insights and CrUX where field data exists.
- Mark unavailable live-browser checks as `NOT_VERIFIED`, not `PASS`.

Every use that affects a project decision should record:

- tool and version/command or official guide URL;
- date, project commit, branch and tested environment;
- scope (paths, routes, viewport, browser and user flow);
- findings, false-positive rationale and limitations;
- corrections made, tests run, re-audit/retest results and evidence links;
- any unavailable capability as `NOT_VERIFIED` with reason and next step.

Keep reports and sensitive screenshots in private evidence storage or a dedicated reports branch, never in the production deploy branch. Continue the mandatory remediation cycle: finding → verify → fix → test → re-audit → close with evidence or document a genuine blocker.

## 6. Acceptance criteria

- Relevant Modern Web Guidance lookups were consulted for material browser-platform decisions, or a reason for not using them is recorded.
- Broad modernization scans were run only when appropriate; findings were context-verified and not applied blindly.
- Browser QA was executed with DevTools where available and safe, or the limitation and fallback are recorded.
- No test result is inferred from a tool's presence or installation alone.
- Confirmed in-scope issues were corrected and retested; unresolved blockers remain explicit.
