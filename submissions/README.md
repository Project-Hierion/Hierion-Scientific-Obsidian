# Submissions

Submission-ready materials for Zenodo, JOSS, and other scholarly venues, organized by project cell — mirroring the droplet's cell-isolation law at the document layer.

## Convention

One project, one folder. Nothing crosses cells.

```
submissions/
├── cadmies/       ← CADMIES ecosystem (IPLD blockstore, vault, harvester)
├── matadisco/     ← Hierion-Matadisco (ATProto PDS, producer, portal)
└── llmdatahub/    ← LLMDataHub reference lane (as applicable)
```

Each project folder subdivides by venue:

```
<project>/
├── zenodo/    ← metadata files, descriptions, FAIR self-assessments
└── joss/      ← paper draft, bibliography, figures, review responses
```

## Rules

1. **Public-safe only.** No credentials, keys, internal SOP mechanics, or operational security details. Anything sensitive lives in droplet cells, referenced abstractly.
2. **Built continuously.** As phases complete, submission-formatted versions land here incrementally — not crammed at deadline.
3. **Standards layer governs format.** ISO 8601 timestamps, ISO 690 citations, FAIR self-assessment discipline per the vault's Note-Taking Protocol.
4. **Living ≠ submitted.** Drafts here are works-in-progress. The actual submission to a venue is a separate, gardener-approved action.

## Status

Structure established 2026-12-20. Tenants arrive as work matures.
