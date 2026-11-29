---
name: google-analytics-implementation
description: "Implement, audit, troubleshoot, document, or validate Google Analytics 4 and marketing measurement. Routes front-end gtag.js/GTM setup, event plans, GA4 Data API reports, Admin API configuration, MCP access, consent, UTMs, and conversion validation to the correct upstream guidance."
---

# Google Analytics implementation — TS Digitais

Use this as the entry point for GA4 work in every TS Digitais project. It is a router and quality gate; it does not replace the upstream skills, Google documentation, property permissions, or live verification.

## Mandatory sources by task

| Task | Open and follow |
|---|---|
| Install/fix GA4 on a website, gtag.js, GTM, event names, tracking plan, UTMs, metric quality, or analytics audit | `upstream/marketing-skills-corey/skills/analytics/SKILL.md` and its relevant references, especially `references/ga4-implementation.md` and `references/gtm-implementation.md` |
| Query sessions, users, events, page views, conversions, revenue, dimensions, or metrics through code | Google's `google-analytics-data-api-basics` skill from `google/skills/skills/analytics` |
| Inspect or manage GA accounts, properties, web streams, settings, key events, custom definitions, Measurement Protocol, or product links | Google's `google-analytics-admin-api-basics` skill from `google/skills/skills/analytics` |
| Ask questions against a live GA4 property through an MCP | Google Analytics MCP setup and its read-only tools: https://developers.google.com/analytics/devguides/MCP |
| Connect GA4 results to marketing decisions, tests, conversion tracking, or attribution | Corey Haines `analytics`, then the relevant `conversion-tracking`, `attribution`, `ab-testing`, `cro`, or `revops` skill |
| Build an operating workflow, reusable integration, or a new skill adapter | Maker Skills `toolify`, `skillify`, or `loopify` as appropriate; inspect the original before use |

The Google skills are for Data API and Admin API development. They explicitly do **not** replace the front-end tag installation workflow. The Corey `analytics` skill handles measurement strategy and implementation. Keep these roles distinct.

## Do not confuse Google identifiers

| Identifier | What it identifies | Example shape |
|---|---|---|
| GA4 property ID | Analytics property | Numeric ID, such as `374628316` |
| Web data stream ID | A web stream inside a property | Numeric ID, such as `5172378942` |
| Measurement ID | The web stream's tag destination | `G-XXXXXXXXXX` |
| Google Tag Manager container ID | A GTM container | `GTM-XXXXXXX` |
| Google Cloud project ID | Project/quota/auth context for API calls | Text identifier, not a GA property ID |

Never derive one identifier from another. Read the exact Measurement ID from the intended web data stream in GA Admin and preserve it verbatim.

## Website tracking workflow

1. **Inspect before editing.** Read the project README/AGENTS instructions, the site's source, existing tags, tag manager containers, consent implementation, canonical domain, redirects, and current analytics integrations. Search for duplicate `gtag.js`, `GTM-`, plugins, hard-coded IDs, and scripts injected by the CMS/hosting layer.
2. **Confirm ownership and destination.** Ask for or inspect the exact GA4 web stream and copy its Measurement ID from Admin. Check the stream's website URL against the actual production host. Do not silently switch between `www`, apex, staging, or legacy domains.
3. **Choose one installation path.** Use either direct Google tag installation or GTM as the source of the GA tag unless the architecture explicitly requires otherwise. Avoid duplicate page_view events from multiple integrations.
4. **Respect consent and privacy.** Read `privacy-by-design/SKILL.md` and, when relevant, `privacy-legal/SKILL.md`. Do not send PII in event names, event parameters, URLs, UTMs, user IDs, form fields, or page titles. Do not fire non-essential analytics before the required consent state. IP anonymization alone is not a privacy compliance solution.
5. **Instrument only useful events.** Start from business decisions and key conversions. Define event names, triggers, required properties, source of truth, and expected counts before implementation. Use Google's recommended event names where applicable; a custom name does not automatically become a recommended GA4 event.
6. **Implement for the actual stack.** In Next.js, use the existing root/layout and Script patterns; account for client-side route transitions, not only the first page load. In WordPress/Wix/other CMS, look for existing plugins or GTM integrations before adding code.
7. **Deploy through the project's documented pipeline.** A commit on GitHub is not proof that production changed. Inspect the Cloudflare/Vercel/host build and deployment result and check the actual production HTML/requests afterward.
8. **Verify live collection.** Use Tag Assistant or GTM Preview when appropriate, GA4 Realtime, DebugView, and browser network requests to `google-analytics.com/g/collect` (or the active tag endpoint). Test the initial page view, a client-side navigation, one meaningful event, and consent rejection/acceptance. Verify the correct Measurement ID appears in the request and check for duplicate events.
9. **Close the loop.** Record the property, stream, Measurement ID, hosts, tag method, consent behavior, event plan, commit/deployment reference, and the verification evidence in the project documentation without publishing credentials or secrets.

## Data API workflow

- Prefer the official Google Analytics Data API `v1beta` client libraries for stable report access.
- Enable `analyticsdata.googleapis.com` in the correct Google Cloud project and configure ADC with the minimum OAuth scope.
- Before combining dimensions and metrics, check `getMetadata` and `checkCompatibility`; do not guess compatibility from labels.
- Use exact property IDs in `properties/{propertyId}` paths.
- Specify timezone-aware complete date ranges and state the reporting window. Cross-check important totals independently and avoid mixing incomplete periods.
- Keep Cloud project ID, property ID, and credentials separate. Never commit ADC JSON, service-account keys, access tokens, or Measurement Protocol secrets.
- Read the language-specific reference in the official skill before writing client-library code.

## Admin API workflow

- Use the official Google Analytics Admin API skill for account/property/stream configuration.
- Use `v1beta` where it covers the operation; consult `v1alpha` only when the requested feature is not exposed by the stable API and explain that it is an early-access surface.
- Read current settings before changing them. Confirm the exact account, property, stream, and effect of the requested operation.
- Changes to access, retention, key events, links, measurement settings, or secrets require explicit authorization. Prefer read-only discovery first.
- Never create a new property or stream just to make a tag work without confirming the intended property with the user.

## MCP and connection rules

- The Google Analytics MCP documented by Google is intended for read-only reporting and property inspection. It uses ADC and the `analytics.readonly` scope; a local Git submodule does not mean it is installed, running, authenticated, or connected.
- Confirm the MCP client configuration and connection status before claiming it is available. Never place credentials in this repository or a project README.
- Use the existing connected Analytics/OpenSEO/Google connector when it is actually authorized and mapped to the intended property. Do not create duplicate service-account flows when an approved connection already works.
- Do not request write scopes for a read-only reporting task.

## Install the upstream skills in a project

Official Google Analytics pair (both API-focused skills):

```bash
npx skills add google/skills/skills/analytics --agent=codex
```

Corey Haines marketing measurement skill:

```bash
npx skills add coreyhaines31/marketingskills --skill analytics --agent=codex
```

To make the local TS Digitais router available in a compatible agent:

```bash
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill google-analytics-implementation --agent=codex
```

Replace `codex` with the actual supported agent target. For global installation, use the Skills CLI's global option only after checking the target agent and install path. Do not assume that installing a skill in one CLI makes it available in ChatGPT, a different IDE, or every project automatically.

## Upstream versions checked

- Google Analytics Agent Skills: `google/skills`, commit `f2e883f30550262efce371c9b7ce5dd700ab4426` (2026-11-29); Apache-2.0.
- Corey Haines Marketing Skills: `coreyhaines31/marketingskills`, commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` (2026-11-26); MIT; analytics skill `2.2.7`.
- Corey Haines Maker Skills: `coreyhaines31/makerskills`, commit `402942cc80d7cf8d51b500e431f9177e4b7160bc` (2026-11-20); MIT.

Review upstream changes before bumping pinned commits. Never imply upstream code or an MCP is running merely because it is documented here.
