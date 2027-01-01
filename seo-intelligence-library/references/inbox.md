# Candidate inbox

Tactics waiting for triage. Nothing here is approved, validated, or safe to
apply to a client yet. Each candidate records the exact claim and what must
be checked before it can become a card in `quick-wins.md` (see the curation
workflow in `../SKILL.md`). Candidates that fail triage move to
`rejected.md` with the reason.

## Format

```text
### [short name]
- Claim:
- Origin: author, date, link
- Commercial interest behind the claim:
- Reproduction needed:
- Official check needed:
- Applicability to TS Digitais clients:
- Status: awaiting triage / in triage / promoted to [ID] / rejected
```

## Awaiting triage (seeded 2027-01-01)

### GSC cannibalization scan
- Claim: Exporting query + page from Search Console and grouping queries with
  2+ pages receiving impressions surfaces cannibalization worth fixing with a
  primary-page decision and internal links.
- Origin: Practitioner method, widely published; exact first source to trace.
- Reproduction needed: Export format, grouping rule, and a decision rule that
  separates harmful splitting from healthy multi-page presence.
- Official check needed: Search Console dimension limits and anonymized-query
  omission.
- Status: awaiting triage

### GSC page-decay decomposition
- Claim: Comparing equivalent periods and splitting a page's decline into
  demand, position, and CTR components prevents rewriting pages whose problem
  is not content.
- Origin: Practitioner method; complements CONTENT-001.
- Reproduction needed: Window choice, seasonality handling, component math.
- Official check needed: Search Status Dashboard update windows.
- Status: awaiting triage

### Bing Webmaster + IndexNow registration
- Claim: Registering a site in Bing Webmaster Tools, submitting changed URLs
  via IndexNow, and monitoring Bing's AI visibility reporting covers the
  Copilot/ChatGPT-search surface that Google-only workflows miss.
- Origin: Official Bing documentation (layer 1) — verify current reporting.
- Reproduction needed: Setup steps, key file, submission limits, what the AI
  report actually shows.
- Official check needed: Bing Webmaster and IndexNow documentation.
- Status: awaiting triage

### AI crawler log analysis
- Claim: Crossing robots.txt rules with server logs shows which AI crawlers
  actually fetch a site and which pages they take, exposing blocked or
  wasted crawl paths.
- Origin: Practitioner method; crawler identities from layer-1 documentation.
- Reproduction needed: User-agent list, log format per host (Cloudflare,
  Apache, Nginx), spoofed-bot caveat.
- Official check needed: OpenAI, Anthropic, Perplexity, and Google crawler
  documentation.
- Status: awaiting triage

### Orphan pages crossed with striking distance
- Claim: Crossing a crawl's orphan-page list with GSC-004 striking-distance
  data prioritizes internal links where demand is already proven.
- Origin: Combination of TECH-001 and GSC-004.
- Reproduction needed: Join key (URL normalization), prioritization rule.
- Official check needed: None beyond the parent cards.
- Status: awaiting triage

### Google Business Profile categories and services audit
- Claim: Comparing a profile's primary/secondary categories and listed
  services against map-pack competitors finds local visibility gaps.
- Origin: Local-search practitioner method (layer 6).
- Reproduction needed: Competitor selection rule, what counts as a gap vs
  keyword stuffing.
- Official check needed: Google Business Profile guidelines on categories
  and services.
- Status: awaiting triage
