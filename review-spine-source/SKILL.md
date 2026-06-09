---
name: review-spine-source
description: Identifies textbook metadata from a cover image, title, author, edition, or ISBN and searches for legal digital access routes. Use when a user asks Codex to find a textbook electronic version, verify an edition, locate official publisher resources, open textbook copies, public previews, library/archive lending pages, or companion sites before ReviewSpine indexing.
---

# ReviewSpine Source Discovery

Use this branch before indexing when textbook identity or legal access is not
confirmed.

## Operating Principle

Search for legal access only. Do not provide pirate links, bypass paywalls,
recommend shadow libraries, or instruct the user how to obtain unauthorized
copies. If no legal digital copy is available, ask the user to provide materials
they are allowed to use.

## Workflow

1. Extract visible metadata from the user's input:
   - title
   - subtitle
   - author/editor
   - edition
   - publisher
   - ISBN
   - language
   - cover image clues
2. If multiple editions match, list candidates and ask the user to confirm.
3. Search legal access routes:
   - publisher page and official companion resources
   - open textbook platforms
   - library catalog or institutional access named by the user
   - Internet Archive or other legal lending pages
   - Google Books or publisher preview pages
   - author course pages or official supplementary material
4. Record findings in `review_spine_output/textbook_metadata.md`.
5. Record source decisions in `review_spine_output/material_source_map.md`.
6. If no usable legal copy is found, stop source discovery and ask for a PDF,
   scan, photos, notes, or other user-provided materials.

## Required Output

Create or update:

- `review_spine_output/textbook_metadata.md`
- `review_spine_output/material_source_map.md`

Use this table in `textbook_metadata.md`:

| Field | Value | Confidence | Evidence |
|---|---|---|---|

Use this table in `material_source_map.md`:

| Source ID | Source Type | Path or URL | Legal Access Basis | Relevant Scope | Notes |
|---|---|---|---|---|---|

## Handoff

After a legal source or user-provided copy is available, route to
`review-spine-index`.
