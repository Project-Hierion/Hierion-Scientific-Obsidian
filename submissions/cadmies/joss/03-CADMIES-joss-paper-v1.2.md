---
type: release-artifact
project: cadmies
doc_id: CAD-JP-001
version: 1.2
date: 2027-01-02
status: DRAFT — gardener review pending
license: CC BY-SA 4.0 (paper text)
---

# CADMIES: a content-addressed knowledge corpus with a curated harvest pipeline and a fine-tuned digital librarian

**Document ID:** CAD-JP-001
**Version:** 1.2 (JOSS-oriented draft, modelled on HM-JP-001)
**Date:** 2027-01-02
**Authors:** Project Hierion (independent research collective)
**Repository:** https://github.com/Project-Hierion/Hierion-CADMIES
**Archive DOI:** to be minted (Zenodo deposit of the concept corpus, v1.0.0)
**License:** Paper CC BY-SA 4.0; software AGPLv3 with Commons Clause; concept text CC BY-SA 4.0

## Summary

CADMIES (Cosmium Angelo Digital Mycorrhizal Intelligence EcoSystem) is a Python-based knowledge system that stores scientific and philosophical concepts as immutable, content-addressed IPLD blocks (DAG-CBOR, SHA-256, CIDv1). The repository ships a curated corpus of 2,318 concepts (to-date) across 15 canonical domains joined by 1,089 cross-domain relationships (to-date); a four-tier scientific validator; a CID generator whose output is deterministic by construction; a harvest pipeline that extracts concepts from conversation exports and mints them; and a fine-tuned conversational librarian, Dr. Amanda Mistral (Mistral 7B, seven training phases), that answers from the corpus. A 12-test offline suite and continuous integration validate the corpus on every push. Alongside the code, the Scientific Obsidian vault documents every phase of the work as an open notebook: polished phase reports, raw session field notes, SOPs, and canon.

## Statement of need

Research knowledge fragments across institutional catalogs, personal notes, and commercial platforms whose metadata is mutable and whose preservation depends on the continued operation of one operator. Existing personal-knowledge tools store notes as opaque documents: the identity of a note is its filename, not its content, so copies silently diverge and provenance is claimed rather than provable. Scholarly knowledge graphs exist, but they are typically built from curated citations rather than from the working record of a project, and their update history is rarely inspectable.

CADMIES addresses this gap for one concrete practice: turning a long-running, conversation-rich research programme into a citable, verifiable, permanently addressable corpus. Its target audience is independent researchers, digital-library maintainers, and small research collectives who (a) accumulate structured conceptual material over months, (b) want each item's identity to be its content, and (c) need provenance and update history to be part of the artifact rather than a promise about it.

Three design decisions distinguish the system from a note-taking application:

1. **Content-addressed identity.** Each concept is canonically encoded (DAG-CBOR) and hashed (SHA-256) into a CID. Re-running the generator on the same concept reproduces the same CID; one changed character yields a different CID. The corpus ships with a `human_id_to_cid` index so that a human-readable name and its content hash can never drift apart unnoticed. Determinism was verified in production: a concept minted independently on two machines hours apart produced a bit-identical CID.
2. **Layered validation and append-only curation.** Concepts pass a four-tier validator (BASIC, STANDARD, RIGOROUS, STRICT) declaring the standard they meet. A full curation pass normalized 817 concepts to 15 canonical domains (original subdomains preserved), merged 17 duplicate pairs, retired 25 operational-debris concepts, and repaired 27 identifiers — all append-only: nothing is deleted, superseded and deprecated items keep their blocks and lineage.
3. **A documented scientific record as a first-class artifact.** The Scientific Obsidian vault (a separate repository) carries polished phase reports, raw session field notes, SOPs, and canon, and is validated automatically twice daily. The claim "this is how the work was done" is therefore checkable against a date-stamped record rather than asserted in a README.

The system is used in production by the Project Hierion research collective: the public gateway at project-hierion.org serves the corpus (2,318 concepts to-date), and the corpus is the knowledge base of the fine-tuned librarian.

## State of the field

Content-addressed knowledge systems build on IPFS/IPLD and related decentralised storage protocols. Knowledge-graph tooling (RDF stores, property-graph databases) offers query and inference at scale but treats identity as a mutable record key and rarely ships provenance as an auditable log. Personal-knowledge-management tools (Zettelkasten-style, especially the Obsidian ecosystem) excel at linking prose but keep identity in filenames and rely on ad-hoc version control. CADMIES sits between these: it borrows content addressing from the IPLD ecosystem, the atomic-note discipline from Zettelkasten practice, and the provenance emphasis of scholarly archives, and packages them for a single self-contained workflow that a small collective can run without a platform dependency.

## Key features

- **CID generator** (`tools/core/cid_generator.py`): deterministic DAG-CBOR + SHA-256 content addressing, with a stable human_id → CID index.
- **Four-tier scientific validator** (`tools/core/scientific_validator.py`): BASIC / STANDARD / RIGOROUS / STRICT validation gates for concept admission.
- **Harvest pipeline**: extracts candidate concepts from conversation exports and mints them into the blockstore (three-tier difficulty levels, auto-relationship wiring).
- **Relationship generator**: three-phase cross-domain edge construction (extract, parse/deduplicate, write) with four typed relations (builds_upon, related_to, specializes, contradicts).
- **CAR export/import**: portable content-addressed bundles for distribution and archival.
- **Public gateway and mycelium map**: a static site over the corpus with search, domain filtering, and JSON-LD structured data.
- **Dr. Amanda Mistral**: a fine-tuned Mistral 7B librarian trained across seven fine-tuning phases on curated data — to-date, 250 human-authored, gardener-reviewed conversational pairs plus open-source corpora (e.g. UltraChat, Stanford Human Preferences) — served locally via Ollama/GGUF.
- **Tests and CI**: a 12-test pytest suite (CID determinism, schema integrity across the corpus, CAR round-trip, standards-layer checks) running in GitHub Actions on every push and pull request.
- **Scientific record**: the Scientific Obsidian vault (polished phases, raw field notes, SOPs, canon), auto-validated twice daily.

## Experience and availability

The corpus has been publicly served at project-hierion.org since 2026 and the repository carries the full source, schemas, tests, and tooling. Installation follows the repository quick start: clone, install `dag-cbor` and `multiformats`, and run any tool. Offline validation runs without credentials. The corpus is released under CC BY-SA 4.0; the code under AGPLv3 with Commons Clause.

## Conflict of interest

The authors declare no competing interests. The work is independent, unfunded research; it references, but is not affiliated with, the IPLD, IPFS, Mistral, or Ollama projects. Upstream guidance and third-party datasets are cited in the repository's COLLABORATIONS-CITATIONS-ACKNOWLEDGEMENTS.md.

## AI Usage Disclosure

Generative AI assistance was used in the development of this software and the preparation of this paper, as follows:

- **Tool:** Proton Lumo (AI assistant), used as a development collaborator by the human author throughout 2026.
- **Where used:** (a) co-development of the CID generator, validator, harvest pipeline and deployment scripts; (b) drafting and revision of documentation, phase reports and this paper; (c) curation-pass scripting. All generated material was subject to human review, correction, and validation before adoption.
- **Human authorship assertion:** The human author (The Gardener) made all core design decisions — the content-addressing model, the validation tiers, the append-only curation rules, the corpus scope — reviewed and validated all AI-assisted outputs, executed and verified all network and repository operations, and authored all public communications and version-control commits personally.

## Eligibility note

This software was developed privately and made publicly available on GitHub on 2026-01-01 (repository creation date; the initial commit is dated 2025-12-31 and preserves the project's earlier local history). Under the Journal's current scope policy requiring at least six months of public development history prior to submission, the eligibility window cleared on 2026-07-01 and is satisfied as of this draft. The public record of development, releases, and issues continues at the repository URL.

## References

- Benet, J. (2014). IPLD — Content-Addressed Data Model. Protocol Labs.
- IPFS Project. IPLD: Interplanetary Linked Data. https://ipld.io
- Jiang, A. Q., et al. (2023). Mistral 7B. arXiv:2310.06825.
- Hu, E. J., et al. (2022). LoRA: Low-Rank Adaptation of Large Language Models. ICLR 2022.
- Dettmers, T., et al. (2023). QLoRA: Efficient Finetuning of Quantized Language Models. NeurIPS 2023.
- Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data 3, 160018.
- Ahrens, S. (2017). How to Take Smart Notes.
- Project Hierion. Hierion-CADMIES repository: source, schemas, tests, documentation. github.com/Project-Hierion/Hierion-CADMIES.
- Project Hierion. Hierion-Scientific-Obsidian: the scientific record. github.com/Project-Hierion/Hierion-Scientific-Obsidian.

## Document control

| Date | Version | Changes |
|---|---|---|
| 2026-12-25 | 1.0 | Initial JOSS-oriented draft for the CADMIES lane (modelled on HM-JP-001 v1.2) |
| 2027-01-02 | 1.1 | Corrected corpus stats to live gateway snapshot (1,089 relationships; 2,318 concepts as of 2026-12-28); test suite count corrected to 12; eligibility note aligned to repository creation date 2026-01-01; removed unverified training-pair count |
| 2027-01-02 | 1.2 | Corpus figures marked to-date; librarian training data stated as 250 human-authored pairs (to-date) plus open-source corpora, per Phase-80D and training-session notes |
