---
name: external-design-library-router
description: Select a small set of relevant, locally available design and content skills from a checked-in external catalog without fetching or installing tools automatically.
---

# External Design Library Router

Use this skill as a selector for optional third-party design and content skills. It does not replace the task-specific first-party skills, the project's approved brand references or visual quality review.

## Source of truth

Read `external/design-library/registry.json`. A skill is available only when:
- its registry entry identifies a valid entrypoint;
- the referenced file exists inside the current repository checkout;
- its license and usage conditions are known;
- its source is explicitly allowlisted for the current environment.

A submodule pointer or registry entry alone does not prove that source files, dependencies, an application, a CLI or an MCP are available.

Do not fetch, clone, install, authenticate, enable remote services or initialize submodules automatically. Do not assume that a listed MCP or application is connected.

## Route by task

Select only the smallest useful set of specialists:
- Social cards, carousels and covers: `ext-guizang-social-card`
- Presentation decks: `ext-guizang-ppt` or `ext-design-agent-slideshow`
- Branding and art direction: `ext-huashu-design` or `ext-design-agent-brand-design`
- General visual craft and layout: `ext-design-agent-design-wiki`
- Monochrome and one-/two-ink print: `ext-mono-color`
- Diagrams and flowcharts: `ext-diagram-design`
- Data-heavy graphics: `ext-design-agent-data-viz`
- Storyboards and motion direction: `ext-design-agent-storyboard` and/or `ext-design-agent-motion-direction`
- Image editing and operations: `ext-design-agent-image-ops`
- Image synthesis guidance: `ext-design-agent-image-generation`
- Visual verification: `ext-design-agent-visual-verify`
- Open Graph implementation guidance: `ext-ogimagecn-code`
- Layout-composition metadata: `ext-350-layout-reference`
- Public read-only web/social research: `ext-agent-reach`
- Chinese copy editing: `ext-humanizer-zh`

Prefer specialist skills over general fundamentals when the task names a concrete system. Load at most two external skills for an ordinary task and at most three for a specialized 3D task. If no valid local skill matches, continue with the first-party skill and tools that are actually available.

## Projects that are not standalone skills

Some catalog entries may refer to applications, plugins, libraries or remote services rather than callable skills. Describe them accurately. Do not claim that an application is running, a CLI is installed, an MCP is connected or a remote service is authenticated unless that state has been tested in the current environment.

## Licenses, assets and security

- Read the original license and NOTICE files before reusing code, assets or substantial text.
- Preserve required license notices and attributions.
- Treat license coverage of code, examples, fonts, images and datasets separately.
- Do not assume that public availability grants commercial, trademark, publicity, property or model-release rights.
- Do not transmit private project context, client assets, personal data or confidential prompts to a third-party provider without authorization.
- Do not activate paid APIs, publishing tools, account connections, telemetry or write-capable MCPs without a separate privacy, permission and cost review plus the user's explicit approval.

## Runtime check

Before loading a selected skill, verify that its entrypoint exists in the current checkout and inspect only the relevant content. A catalog record is discovery metadata, not proof of runtime availability or permission to execute.