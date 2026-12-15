---
name: image-asset-ingestion
description: Ingest, verify, reference and responsibly manage third-party or user-supplied image assets for visual work using an approved storage integration.
---

# Image Asset Ingestion

Use this skill when a visual task needs an external image or a user-supplied asset that must be inspected, referenced, temporarily stored or recovered.

## Source and rights

1. Prefer the original publisher, official archives, press/media pages or reputable licensed providers.
2. Check the actual license and permitted use separately. A successful download does not grant publication rights.
3. Record attribution exactly when required. Use `unknown` when the license cannot be verified; never describe an asset as commercially cleared without evidence.
4. Do not bypass login walls, paywalls, bot checks, hotlink restrictions or other access controls.

## Workflow

1. Confirm the intended use, output channel and whether the asset is supplied by the user or retrieved from a public source.
2. Inspect the file type, dimensions, size, visual contents and applicable rights before use.
3. Check whether an approved private asset-storage integration is actually available in the current environment. Inspect its documented tools, schemas, scopes, retention and access controls before calling it.
4. Store client/project assets only in that project's authorized private workspace. Public storage is appropriate only when the image is deliberately intended to be public and the user has authorized that distribution.
5. Keep provenance metadata with the project: source URL, source page, creator, license, attribution, retrieval date, file type and any expiry or usage restrictions.
6. Use a returned asset URL or identifier only within its documented access and retention period. Do not assume temporary links are permanent archives.
7. Recover or delete an asset only through a documented, authorized storage action. Confirm the result before claiming that the asset was stored, recovered or removed.

## Privacy and security

- Never put a client image, prompt, source file, asset identifier, private endpoint, account detail or storage configuration into this public skills repository.
- Never place API keys, bearer tokens, cookies or signed URLs in code, prompts, public logs or browser bundles.
- Treat bearer-style temporary file URLs as credentials; share them only with the intended audience.
- Do not copy private assets into a public bucket merely to make them easier for an agent to access.
- Follow the configured retention policy and the client's rights/consent requirements.

## Fallback

If no approved storage integration is available, keep the asset in the authorized private project workspace or provide the user with the source URL and explain the limitation. Do not invent tool names, endpoints or storage capabilities, and do not claim an upload succeeded without positive confirmation.