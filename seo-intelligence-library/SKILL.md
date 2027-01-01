---
name: seo-intelligence-library
description: Retrieve, evaluate, and apply practical SEO, AEO, and GEO tactics from the maintained TS Digitais playbook. Use when auditing a client, researching search opportunities, planning content improvements, or validating search visibility.
---

# SEO & GEO Intelligence Library

Use this skill as a tactical reference, not as a list of guaranteed ranking hacks. Every tactic must be checked against the client's own data, current platform behavior, site context, and the evidence standard in the reference library.

## Operating rules

1. Start with first-party client data when available: Google Search Console, GA4, analytics exports, crawl data, CRM outcomes, and verified business information.
2. Never claim that a query is a prompt used in an AI assistant merely because it is long or conversational. GSC records Google Search queries.
3. Separate observations, calculations, hypotheses, and recommendations in every report.
4. Do not infer causation from impressions, clicks, CTR, or ranking changes alone. Use comparable date windows and controls where possible.
5. Preserve privacy: do not expose client query exports, personal data, credentials, or private URLs in public examples.
6. Verify current Google/Bing/platform documentation before using API endpoints, indexing mechanisms, schema features, or policy-sensitive tactics.
7. Prefer free and first-party methods. Clearly mark paid dependencies and never trigger spend without authorization.
8. Do not use tactics that manipulate links, evade quotas, create doorway pages, mass-produce low-value content, or misrepresent entities/facts.

## Workflow

1. Identify the business, target market, language, conversion goal, and site/property.
2. Check available permissions and use read-only access by default.
3. Select relevant tactics from `references/quick-wins.md`.
4. For each tactic, record its ID, prerequisites, exact procedure, expected signal, caveats, cost, and source.
5. Inspect the actual destination page before recommending edits.
6. Prioritize by relevance, opportunity size, confidence, effort, and risk—not by a single metric.
7. Create a change backlog. Do not publish changes unless the task authorizes implementation.
8. Record baseline, change date, affected URLs, comparison window, and follow-up result.

## Required output

For each candidate opportunity:

- **Finding:** what the data actually shows.
- **Evidence:** source, property, date range, filters, and sample size.
- **Interpretation:** why it may matter; label uncertainty.
- **Recommended change:** specific page/section/action.
- **Validation:** metric and recheck date.
- **Confidence:** high / medium / low, with reason.
- **Risk and cost:** platform-policy, privacy, technical, and paid-tool considerations.

Load `references/quick-wins.md` for tactics and `references/hack-card-template.md` before adding new entries.
