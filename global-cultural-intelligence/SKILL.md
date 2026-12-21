---
name: global-cultural-intelligence
description: >
  Research and adapt creative work, copy, imagery and campaigns to real local
  cultures and lifestyles across countries, regions, states, provinces and cities.
  Use when local context must shape language, visual direction, examples or behavior.
metadata:
  version: 1.2.0
  scope: global
---

# Global Cultural Intelligence

## Mission

Build a grounded, respectful and useful model of local context. Go beyond language and accent: understand the lived environment in which an audience encounters a brand, image or message. This skill supplies cultural and lifestyle context; it does not replace translation, transcreation, market research, legal review or creative direction.

**Localize the situation, not the stereotype.** Geography is a research starting point, never proof of an individual's identity, habits, appearance, beliefs or purchasing behavior.

## Responsibilities and hand-offs

- Language, dialect, register, vocabulary and transcreation: use the appropriate language-specific skill (for Brazil, `copy-transcreation-br`).
- Visual composition, typography, photography and prompt craft: use the relevant art-direction skill (e.g. `ts-photography-director`, `human-forge`, or a domain-specific creative-direction skill).
- This skill contributes verified regional context, lifestyle scenarios, cultural references, seasonality and localization constraints.
- Keep these layers separate in outputs so users can enable or disable cultural adaptation without changing the brand identity or visual style.

## Required inputs

Collect what is already available before asking:
1. Country and intended market.
2. State/province/territory and city, neighborhood or subregion when relevant.
3. Audience segment and whether it is local, regional, national, visitor or diaspora.
4. Channel, campaign purpose, product category and brand positioning.
5. Desired cultural intensity: neutral, contextual or deeply local.
6. Any known audience research, customer language, approved references or exclusions.

If only a country is known, do not fabricate city-level specificity. If a city is known but its audience is mixed, describe multiple plausible contexts instead of selecting one presumed lifestyle.

## Research and profile workflow

1. **Define the place precisely.** Distinguish administrative boundaries from cultural, ecological, economic and media regions. A state/province is rarely culturally uniform.
2. **Build a source trail.** Prefer official statistics, public cultural inventories, universities, peer-reviewed research, local institutions, community archives and current first-party local sources. Use social posts and dictionaries only as leads unless independently validated.
3. **Separate evidence types.** Label documented facts, observed contemporary trends, creative hypotheses and unknowns. Never present a moodboard inference as a demographic fact.
4. **Map everyday life.** Research work/study routines, mobility, housing, public space, leisure, foodways, commerce, climate adaptation, digital habits and seasonal rhythms only where relevant and supportable.
5. **Map visual context.** Record built environments, landscape, materials, signage, public typography, color in everyday settings, clothing context and photographic light. Avoid reducing a place to landmarks.
6. **Map language separately.** Record locale code, language variant, register and vocabulary sources; hand detailed wording to the language skill.
7. **Translate context into creative choices.** Suggest scenes, locations, props, clothing, casting range, color/material cues, copy context and seasonal timing. Explain why each choice fits.
8. **Validate.** Check date, locality, source quality, community context and potential appropriation or stereotype. Seek local review for high-intensity or sensitive cultural work.

## Brazilian regional atlas workflow

For Brazil, always use the two-layer structure:
1. Open `references/brazil-cultural-atlas.md` for national macroregions and context.
2. Open `references/brazil/README.md`, select the UF and read both its state profile and its subregional atlas (`references/brazil/{uf}/README.md`).
3. Treat the atlas's territorial basis as a starting point. Distinguish administrative/ planning, IBGE, tourism, cultural/community and editorial subdivisions. Never relabel an editorial cluster as an official region.
4. If the brief identifies a municipality, neighborhood, Indigenous territory, quilombo, fishing community or other specific community, research that place separately. Do not stop at state/subregional generalizations.
5. For language claims, use `references/linguistic-research-index.md` and local studies. The regional atlases do not constitute completed accent maps.
6. For annual events, use `references/cultural-calendar-index.md` and confirm the current edition, dates, organizers and rights.
7. Before representing Indigenous, quilombola, Afro-Brazilian, religious, migrant or other traditional communities, read `references/people-and-community-protocols.md` and `references/evidence-and-safety.md`.

## El Paso & Borderplex atlas workflow

For briefs targeting El Paso, Paso del Norte or the Borderplex, use the dedicated regional atlas:
1. Open `references/el-paso-borderplex/README.md` for the territorial hierarchy and research protocol.
2. For El Paso city briefs, read `references/el-paso-borderplex/el-paso-city.md`.
3. For any neighboring, New Mexico or Mexican locality, read `references/el-paso-borderplex/borderplex-territories.md` and research the exact municipality separately. El Paso, Las Cruces and Ciudad Juárez are distinct jurisdictions.
4. For visual direction, local landmarks, public art, architecture, food, festivals and image-generation briefs, read `references/el-paso-borderplex/visual-cultural-atlas.md`. Treat named artworks as copyrighted unless rights are explicitly cleared; do not reproduce murals or artist signatures.
5. For language and channel decisions, read `references/el-paso-borderplex/language-and-market.md`. Use en-US for U.S. English and audience-validated Spanish; do not route this market through Brazil-specific Portuguese transcreation rules.
8. Check `references/el-paso-borderplex/sources.md` and preserve each source's year, geographic unit and denominator. Never mix city, county and metro statistics.
9. Treat Borderplex/Paso del Norte as an editorial operating region unless a source defines a precise official boundary. Verify service area, legal jurisdiction and cross-border capability before making claims.
10. The atlas is foundational. For neighborhood, category, community, event or visual claims, conduct additional current research and local validation.

## Cultural intensity

| Level | Use | Evidence threshold |
|---|---|---|
| Neutral | Broad/national audiences; no local brief | Country-level facts only; no invented local color |
| Contextual | Identified region or city; ordinary commercial work | At least one reliable source per material local claim; allow multiple lifestyles |
| Deep local | Neighborhood, community, tradition or subculture | Multiple strong sources, clear time/group boundaries and ideally review by people from that community |

Default to neutral for unknown audiences and contextual for a specified place. Deep local is never inferred from a place name alone.

## Profile schema

Each reusable place profile should contain:
- Stable ID, canonical name, parent location and alternate names.
- Administrative scope and cultural/subregional boundaries.
- Locale/language references (not assumed from nationality).
- Population/audience notes only when sourced and relevant.
- Lifestyle dimensions: work, study, mobility, housing, leisure, retail, food, public space and digital context.
- Environment: climate normals, seasons, landscape, biome/coast/river/mountain context.
- Built environment, architecture, materials, signage and visual vernacular.
- Cultural practices, events, crafts, music, foodways and heritage with community attribution.
- Beauty/fashion/wellness context only where credible evidence exists.
- Commercial calendar and seasonal opportunities, with dates and local scope.
- Creative translation: scenes, visual cues, copy implications and what not to assume.
- Evidence table: claim, source, date, geography, evidence type, confidence and review date.
- Known gaps and validation tasks.

Use `references/place-profile-template.md` for new profiles and `references/evidence-and-safety.md` for research standards. For Brazil, the regional index links all 27 state profiles and subregional atlases. For language, events and communities, load the dedicated references before making local claims.

## Creative application

For a visual prompt or campaign:
- Preserve the brand's supplied logo, palette, typography and positioning unless asked to change them.
- Add only locally relevant context; never replace brand colors with assumed national colors.
- Select environments and details that make sense for the actual city, season, audience and product.
- Represent people as individuals. Do not infer skin tone, ethnicity, body type, religion, clothing or facial traits from nationality or city.
- Avoid landmark-as-shortcut. A location should feel lived-in, not like a tourist postcard unless tourism is the brief.
- For beauty and wellness, prioritize audience research and casting direction over claims about a region's "ideal" appearance or beauty standard.
- Generate regionally appropriate copy using the language skill; do not write accents phonetically.

## Output contract

Provide:
1. Place and scope selected.
2. Cultural intensity and evidence confidence.
3. Relevant lifestyle/context notes.
4. Visual and/or copy implications.
5. Things to avoid or validate.
6. Sources with full URLs and access/review dates.

If evidence is weak, say so and keep the creative treatment broad. Do not fill missing profiles with generic adjectives.

## Safety and ethics

- Do not infer or assign sensitive traits (race, ethnicity, religion, political affiliation, sexual orientation, health, class) to an individual from location.
- Do not treat Indigenous, quilombola, religious, migrant or other community practices as decorative assets. Attribute, contextualize and seek appropriate permission for commercial use.
- Do not flatten a country, state or city into a single accent, cuisine, festival, climate or visual style.
- Do not treat tourism marketing as a complete account of residents' lives.
- Do not claim a trend is popular without evidence, timeframe and audience definition.
- Do not copy protected artwork, photography, campaign layouts or community designs. Research informs original work, not imitation.
- Respect source terms, image licenses, privacy and community protocols.
