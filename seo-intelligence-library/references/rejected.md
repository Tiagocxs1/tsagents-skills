# Rejected and retired tactics

Ideas that failed triage or were retired, kept here with the reason so they
are not re-imported the next time they go viral. A rejection is about the
claim as stated; a narrower, honest version may still enter through
`inbox.md` as a new candidate.

## Rejected

### Treating long GSC queries as confirmed AI prompts
- Claim as circulated: A regex for long queries in Search Console "shows the
  prompts people type into ChatGPT" and answering them guarantees GEO gains.
- Why rejected: Search Console records Google Search queries. Length alone
  does not prove an AI-assistant prompt, and high impressions with low clicks
  has many causes besides a missing answer. The honest version of this
  procedure is card GSC-001.
- Recorded: 2027-01-01

### `llms.txt` as a Google ranking requirement
- Claim as circulated: Publishing `llms.txt` is required (or directly rewarded)
  for Google AI features.
- Why rejected: No official Google documentation states this requirement.
  The file may still be a cheap experiment for other engines, but it must be
  labeled a hypothesis with its own measurement, never a ranking factor.
- Recorded: 2027-01-01

### Google Indexing API for ordinary pages
- Claim as circulated: Submitting any page through the Indexing API forces
  fast indexing.
- Why rejected: Official eligibility is limited to specific page types
  (e.g. job postings and livestreams). A 200 response is not proof of
  indexing, and the API is not a substitute for crawlability and quality.
  See TECH-001.
- Recorded: 2027-01-01

### Rotating service accounts to bypass API quotas
- Claim as circulated: Cycling credentials multiplies Indexing API quota.
- Why rejected: Quota evasion; policy-incompatible and risks the client's
  properties and accounts.
- Recorded: 2027-01-01

### Manipulative link schemes and doorway page generation
- Claim as circulated: Automated link building or mass near-duplicate pages
  reliably lift rankings.
- Why rejected: Covered by Google's spam policies; risk falls on the client.
  Programmatic pages are only acceptable with unique value per page and real
  demand, triaged as their own candidate.
- Recorded: 2027-01-01

## Retired

None yet. Cards removed from `quick-wins.md` move here with the retirement
date, the evidence that outdated them, and any replacement card ID.
