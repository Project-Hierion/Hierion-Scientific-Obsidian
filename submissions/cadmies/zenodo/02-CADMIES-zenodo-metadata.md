---
type: release-artifact
project: cadmies
doc_id: CAD-ZD-002
version: 1.0
date: 2026-12-25
status: DRAFT — gardener review pending
license: CC BY-SA 4.0
---

# CADMIES Zenodo Deposit — Metadata Sheet (field by field)

Copy each field into the Zenodo deposit form. This is the sheet that makes the deposit reproducible.

## Deposit basics
| Field | Value |
|---|---|
| Resource type | Dataset (or Software — pick **Dataset**; the deposited artifact is the corpus) |
| Title | CADMIES Concept Corpus: Cosmium Angelo Digital Mycorrhizal Intelligence EcoSystem (2,318 concepts) |
| Version | 1.0.0 |
| Publication date | 2026-12-25 (deposit date; Gardener sets actual on publish) |
| Language | English |
| License | CC BY-SA 4.0 |
| Access | Public (open access) |
| DOI (concept) | to be minted — record it here after publish |
| DOI (version) | to be minted — record it here after publish |

## Creators
| Name | ORCID | Affiliation |
|---|---|---|
| The Gardener | 0009-0000-8877-2731 | Independent researcher, Project Hierion |
| Project Hierion | — | Independent research collective |

Note: Zenodo creator field order puts the human first (the ORCID anchor), the collective as a second:
- The Gardener — Independent researcher — ORCID https://orcid.org/0009-0000-8877-2731
- Project Hierion — Independent research collective

## Description
Paste the body of `01-CADMIES-zenodo-description.md` (everything from "CADMIES (Cosmium Angelo..." through the last line).

## Keywords
CADMIES; Project Hierion; knowledge graph; content addressing; IPLD; CID; DAG-CBOR; decentralized knowledge; scientific knowledge management; Semantic Web; FAIR data; knowledge corpus; concept graph; provenance

## Related identifiers
| Relation | Identifier | Notes |
|---|---|---|
| isPartOf / isSupplementTo | https://github.com/Project-Hierion/Hierion-CADMIES | The repository this corpus ships from |
| isSupplementTo | https://github.com/Project-Hierion/Hierion-Scientific-Obsidian | Scientific record: phases, field notes, SOPs |
| isRelatedTo | https://orcid.org/0009-0000-8877-2731 | Author identity |
| isRelatedTo | https://project-hierion.org/ | Public gateway |
| isVersionOf | concept DOI (fill on publish) | All-version DOI anchor |

## Notes (optional field — leave BLANK)
The copyright field is deliberately skipped (gardener choice; also noted in the Matadisco closeout). Do not add/alter it.

## Post-publish task
Fill the two DOI fields above; add DOI to the CADMIES README Zenodo badge (currently "DOI pending"); link the work on ORCID (0009-0000-8877-2731); record in the cell notes; bump the vault submission folder from PLACEHOLDER to the real metadata.
