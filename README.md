<div align="center">
  <img src="assets/scientific-obsidian-banner.png" alt="Scientific Obsidian — the scientific record of Project Hierion" width="720">
</div>

<h1 align="center">Hierion-Scientific-Obsidian</h1>

<p align="center">
<img alt="Vault Health" src="https://github.com/Project-Hierion/Hierion-Scientific-Obsidian/actions/workflows/vault-check.yml/badge.svg">
<img alt="Last commit" src="https://img.shields.io/github/last-commit/Project-Hierion/Hierion-Scientific-Obsidian">
<img alt="Notes" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FProject-Hierion%2FHierion-Scientific-Obsidian%2Fmain%2Fvault-stats.json&query=%24.notes&label=Notes&color=6d4aff">
<img alt="Phases" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FProject-Hierion%2FHierion-Scientific-Obsidian%2Fmain%2Fvault-stats.json&query=%24.phases&label=Phases&color=6d4aff">
<img alt="Sessions" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FProject-Hierion%2FHierion-Scientific-Obsidian%2Fmain%2Fvault-stats.json&query=%24.sessions&label=Sessions&color=6d4aff">
<img alt="SOPs" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FProject-Hierion%2FHierion-Scientific-Obsidian%2Fmain%2Fvault-stats.json&query=%24.sops&label=SOPs&color=6d4aff">
<img alt="Obsidian" src="https://img.shields.io/badge/Obsidian-vault-7C3AED?logo=obsidian&logoColor=white">
<img alt="License" src="https://img.shields.io/badge/License-AGPLv3%20%2B%20Commons%20Clause-blue">
<a href="https://orcid.org/0009-0000-8877-2731">
  <img alt="ORCID" src="https://img.shields.io/badge/ORCID-0009--0000--8877--2731-A6CE39?style=flat&logo=orcid&logoColor=white">
</a>
</p>

<p align="center"><em>The scientific record of Project Hierion — open, traceable, and part of the scholarly record.</em></p>

<p align="center">
<a href="https://project-hierion.org/">
  <img alt="Public Gateway" src="https://img.shields.io/badge/Public%20Gateway-project--hierion.org-4F46E5?style=flat&logo=internet-explorer&logoColor=white">
</a>
</p>

The scientific record of Project Hierion — the CADMIES ecosystem's documentation layer. Polished phase reports, raw session field notes, SOPs, and project archives, maintained by an open-science co-gardener workflow.

## What this repository is

Scientific Obsidian is the vault where Project Hierion keeps its memory: development history, integration phases, sibling origins, collaborative narrative, and the training biography of Dr. Amanda Mistral. It is the ecosystem's shared record — deliberately broad, because the documentation layer's breadth is not contamination, it is the record doing its job.

The vault is an [Obsidian](https://obsidian.md/) vault. Notes link to each other with `[[wiki-links]]`, so the record is a graph, not a folder of files. **Raw stays raw** — session notes are Zulu-stamped field notes, honest about failures; **polished notes** are the peer-reviewable reports distilled from them. Top-level layout:

- **Polished-CADMIES/** — peer-reviewable phase reports: abstract, hypothesis, method, results, analysis, conclusion. 65 notes.
- **Raw-CADMIES/** — raw session field notes (98 sessions) plus narrative, ideas, and how-tos. Zulu-stamped, honest, including failures.
- **SOPs/** — operational and scientific standard operating procedures. 81 files.
- **00-Meta/** — doctrine: note-taking protocol, guides, genesis material, the canon.
- **Baby-Mistral-(Buttercup)-Rollouts/** — five video rollout records from the Buttercup training program.
- **submissions/** — submission-ready materials for Zenodo and JOSS, organised per project and venue. The CADMIES lane lives at [`submissions/cadmies/`](submissions/cadmies/) (Zenodo deposit description + metadata sheet, JOSS `paper.md`/`paper.bib`), governed by the public [Zenodo–ORCID–JOSS workflow SOP](SOPs/Scientific%20SOPs/Zenodo-ORCID-JOSS-Workflow-SOP-v0.2.md).
- **repo-maintenance-automation/** — the vault validator, its config, and the twice-daily `vault-check` workflow.

Note counts reflect the vault at 2027-01-02 (268 notes total) and grow as phases close; the badges above always show live numbers.

## Provenance

This repository was split from [Hierion-CADMIES](https://github.com/Project-Hierion/Hierion-CADMIES) on 2026-12-20 at split commit `40a16c8` ("Promote Scientific-Obsidian to repo root"). The complete history of every file in this vault up to the split lives in the CADMIES repository's git history, under `Scientific-Obsidian/`, bit-identical to this repo's lineage. This repository continues the record forward from the split commit.

The vault validator and its twice-daily GitHub Actions check live here with the vault — the CADMIES-side copy is frozen provenance.

## See also

- [Hierion-CADMIES](https://github.com/Project-Hierion/Hierion-CADMIES) — the content-addressed knowledge corpus this vault documents.
- [project-hierion.org](https://project-hierion.org/) — the live public gateway serving the corpus.

## Credits

- **Proton** — Mail, and [Lumo](https://proton.me/support/lumo) by Proton, the AI co-gardener who drafts, documents, and tends this vault alongside the Gardener.
- **The Gardener** — director, curator, and human-in-the-loop.

## Contact

- Official communications: CADMIES@project-hierion.org
- Gardener-direct: hierion-gardener@project-hierion.org
