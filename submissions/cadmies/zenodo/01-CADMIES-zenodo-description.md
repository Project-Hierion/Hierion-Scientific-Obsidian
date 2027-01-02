---
type: release-artifact
project: cadmies
doc_id: CAD-ZD-001
version: 1.0
date: 2026-12-25
status: DRAFT — gardener review pending
license: CC BY-SA 4.0
---

# CADMIES Concept Corpus — Cosmium Angelo Digital Mycorrhizal Intelligence EcoSystem

**Title (Zenodo field):** CADMIES Concept Corpus: Cosmium Angelo Digital Mycorrhizal Intelligence EcoSystem (2,318 concepts)

## Description (Zenodo upload description — paste as Markdown)

CADMIES (Cosmium Angelo Digital Mycorrhizal Intelligence EcoSystem) is a content-addressed corpus of validated cross-domain knowledge concepts — built to connect knowledge across disciplinary boundaries.

**What this artifact contains**

- `concepts/` — every concept JSON (source of truth, one file per concept)
- `cadmies.car` — the full content-addressed bundle (CAR), regenerated fresh at release time
- `human_id_to_cid.json` — the human_id → CID index mapping every concept name to its content hash
- `CHECKSUMS.sha256` — SHA-256 of every file in this deposit
- `RELEASE-README.md` — schema summary, verification procedure, license, identity

**Why it exists**

Knowledge fragments across institutional catalogs and commercial platforms, where metadata can be silently altered and preservation depends on a single operator. CADMIES counters this by content-addressing each concept: its identifier is a cryptographic hash derived directly from the content, so any third party can re-run the generator and reproduce the identical hash. Every concept is assigned one of four declared validation tiers — BASIC, STANDARD, RIGOROUS, STRICT — recorded in its metadata, so readers can judge for themselves how thoroughly it was checked.

**Provenance and integrity**

Every concept records its creation date, creator, harvester version, and version lineage (supersedes / superseded_by). Concepts are minted by the harvest pipeline and reviewed before entering the corpus. A full curation pass completed in December 2026 normalized domains to 15 canonical domains (original subdomains preserved), merged duplicates, and retired internal operational records — all append-only: retired items remain in the corpus with a retired status, and nothing is deleted. Raw source conversations are intentionally not retained, as they contain personal material.

**How to verify**

1. Install `dag-cbor` and `multiformats` (Python ≥3.10).
2. `sha256sum -c CHECKSUMS.sha256`
3. Compare each concept JSON with its CID in `human_id_to_cid.json`: re-running `cid_generator.py` on the JSON must reproduce the same CID.
4. Import the CAR: `python tools/import_from_car.py cadmies.car`

**Links**

- Repository: https://github.com/Project-Hierion/Hierion-CADMIES (AGPLv3 with Commons Clause — code; CC BY-SA 4.0 — concept text)
- Live gateway: https://project-hierion.org/
- Proof of record: https://github.com/Project-Hierion/Hierion-Scientific-Obsidian (phases, raw session notes, SOPs)
- ORCID: https://orcid.org/0009-0000-8877-2731

**License**

Concept text: CC BY-SA 4.0 (as recorded in each concept metadata.license). Tools and repository code: AGPLv3 with Commons Clause. This deposit: CC BY-SA 4.0.

**Versioning**

Each harvest release is a new version of this record under one concept DOI. v1.0.0 = the 2,318-concept canonical library (Phase 84B, December 2026).

**Datasets and software this corpus was built with**

Mistral 7B (Apache 2.0), Ollama, llama.cpp, Unsloth, HuggingFace PEFT/TRL, UltraChat, Stanford Human Preferences Dataset, FineGrainedRLHF, plus the citations recorded in the repository's COLLABORATIONS-CITATIONS-ACKNOWLEDGEMENTS.md. Every source is cited and honored.
