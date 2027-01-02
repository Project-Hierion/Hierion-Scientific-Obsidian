---
type: sop
project: project-hierion (ecosystem-wide)
doc_id: PH-SOP-001
version: 0.2
date: 2027-01-02
status: DRAFT — public-safe edition, maintainer review pending
governs: the scholarly-record lane of all Project Hierion projects
---

# SOP: Zenodo — ORCID — JOSS Workflow (Project Hierion scholarly-record lane)

Version 0.2 — public-safe edition. Describes the public procedure only; internal
operational detail is deliberately excluded.

## 0. Purpose and scope

One repeatable procedure for taking a Project Hierion project into the scholarly record:

- a **Zenodo** archival deposit with a versioned DOI,
- the **ORCID** record wired as the human identity anchor,
- a **JOSS** (Journal of Open Source Software) paper,
- and the maintainer-only actions, clearly marked.

Scope: any Project Hierion repository. Out of scope: arXiv/journal submissions,
commercial-venue publication.

## 1. Standing facts (fill once, reuse)

| Fact | Value |
|---|---|
| Maintainer git author | `A human simply known as The Gardener <hierion-gardener@project-hierion.org>` |
| Maintainer ORCID | `0009-0000-8877-2731` |
| JOSS account | `@Hierion-Gardener` |
| Zenodo login | maintainer, via ORCID (the identity action stays with the human) |
| Deposit licence convention | data corpora CC BY-SA 4.0; software per its repo licence |
| Copyright field on Zenodo | intentionally left blank |

## 2. Operating principles

- Deposits are prepared in a private staging workspace; only the finished artifact is uploaded.
- Generated bundles (CAR/JSON archives) are uploaded to the archival service, never committed to git.
- Every file headed for a public deposit gets a privacy review: no credentials, keys, personal data, or internal operational details.
- Markdown is canonical; PDFs are export-on-demand, stamped with version and date.
- One ORCID anchor for the human author; the collective is credited alongside.
- All commits are authored by the human maintainer.

## 3. Phase A — Pre-deposit preparation

1. Confirm the artifact contents with the maintainer (a decision, not a default).
2. Privacy-review every file headed for the deposit.
3. Build the artifact whole in staging:
   - concept/data files (source of truth, verbatim copies),
   - freshly regenerated CAR (record its checksum and concept count),
   - `human_id_to_cid.json` (or equivalent index),
   - `RELEASE-README.md` (what this is, schema summary, licence, ORCID, repo pointer, how to verify),
   - `CHECKSUMS.sha256` — SHA-256 of every staged file.
4. Write the **metadata sheet** (field by field: title, version, licence, creators with ORCID, keywords, related identifiers).
5. Prepare the **description text** (the deposit's Markdown description).

Deliverable: a staged artifact tree + metadata sheet, both checksum-verified.

## 4. Phase B — Zenodo deposit (MAINTAINER ONLY — the click-through)

The identity action stays with the human. Assistants prepare; the maintainer publishes.

1. Log in to zenodo.org with ORCID.
2. New upload → **Dataset** (or Software, per deposit) → fill from the metadata sheet.
3. Upload the staged artifact files.
4. Title, version, description (Markdown), keywords, related identifiers.
5. Licence: deposit CC BY-SA 4.0; record the code licence in the description.
6. Leave the copyright field blank (deliberate choice).
7. Publish → Zenodo mints a **concept DOI** (all versions) and a **version DOI** (this release). Record both.
8. Verify resolution: both DOIs resolve; record the DOI strings verbatim.

## 5. Phase C — Wiring the triangle (GitHub ↔ Zenodo ↔ ORCID)

1. Link the GitHub release to the deposit (Zenodo related identifiers → the tagged GitHub release).
2. **ORCID**: add the deposit as a work on 0009-0000-8877-2731 with the version DOI; title = deposit title; type = dataset/software; URL = DOI.
3. Add the DOI to the repo README badge (replacing any "DOI pending" placeholder) and to CITATION/BibTeX if present.
4. Record the DOI in the project notes and flip the vault submission folder from placeholder to the real metadata.
5. Optional but expected: Software Heritage archival request; OpenAIRE indexing is automatic.

## 6. Phase D — JOSS paper (draft → submit)

1. Draft `paper.md` and `paper.bib` in a branch of the project repository (the venue requires the paper to live in git with the software). Required sections: Summary, Statement of need, State of the field, Key features, Experience and availability, Conflict of interest, AI Usage Disclosure, References (≤ ~1,800 words total).
2. **AI Usage Disclosure is mandatory** (tool, where used, nature of assistance, human-authorship assertion).
3. **Impact framing**: research impact or credible near-term significance — adopters, publications, benchmarks, reproducible analyses.
4. **Eligibility gate**: ≥6 months of public development history (releases, issues, PRs) before submission. If the window is not open, defer to the earliest-safe date rather than risk a technical rejection.
5. Submit via the JOSS web form (maintainer account); review runs as an open GitHub issue with ≥2 reviewers.
6. At acceptance, the venue asks for the archived DOI (the Zenodo version DOI) in the review thread → supply it (Phases B/C already done).
7. On publication: JOSS mints its own Crossref DOI; record it in the project notes and on ORCID.

## 7. Phase E — Post-publication record

- Project notes: DOI(s), deposit URL, ORCID work, JOSS DOI (when minted), dates.
- Scientific vault: a polished phase note for the publication.
- FAIR self-assessment (Findable / Accessible / Interoperable / Reusable) — honest, misses included.

## 8. Who does what (authority model)

| Step | AI assistant | Human maintainer |
|---|---|---|
| Stage artifact, privacy review, checksums | ✔ | — |
| Write metadata sheet + description | ✔ | review |
| Zenodo upload / publish / DOI | — | ✔ |
| ORCID work entry | — | ✔ |
| Repo doc edits (README badge etc.) | draft | approve, commit |
| JOSS paper draft | ✔ | review, approve, submit |
| JOSS form submission | — | ✔ |

## 9. Open items before this lane executes (CADMIES)

- Maintainer: approve artifact contents and this SOP text.
- Maintainer: decide the version string for the corpus release (`v1.0.0` proposed).
- Maintainer: Zenodo click-through (Phase B).
- Prepare the `paper.md` / `paper.bib` branch for JOSS (Phase D).
