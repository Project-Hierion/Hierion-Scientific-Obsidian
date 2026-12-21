---
type: field-note
session: 075
date: 2026-12-20
status: Complete
tags: [split, scientific-obsidian, cadmies, validator, migration, audit, field-notes]
---

> ⚠️ RAW NOTE — Work in progress. May contain half-formed ideas, typos,
> unfiltered thoughts, and coded messages for fellow gardeners.
> For polished documentation, check Polished CADMIES or promote this note.

# Session 075 — 2026-12-20 — The Split Cleanup: Pointing CADMIES at Scientific Obsidian

Related: [[Phase-085-Official-Email-Identity-Migration]], [[Session-074-2026-12-20-The-Identity-Migration]]

All timestamps Zulu.

## What This Session Is

Follow-up to the 2026-12-20 repo split: the vault now lives in its own repo
(Hierion-Scientific-Obsidian). CADMIES still carries the frozen copy and the
machinery that watches it. This session does the cleanup — audit first, then
pointer hygiene, then the validator's relocation planning.

## Pre-Work Audit (co-gardener's verification pass)

Before changing anything I re-checked the prior session's work for goofs.

- **Verified clean:** the SO repo has the full 11-commit provenance chain
  (five vault commits from CADMIES lineage + split commit + README +
  submissions + protocol v1.5.0 + spore). SHA-1, remote tracking works,
  push/fetch round-trips fine.
- **Verified clean:** the CADMIES frozen copy matches the SO repo at split
  time — the only diffs are the intentional post-split ones (protocol rename,
  new spore note). No content was lost or truncated in the transplant.
- **Found (cosmetic, harmless):** the SO worktree still carries a handful of
  untracked leftovers from the transplant surgery: empty `Scientific-Obsidian/`
  dir, `CADMIES-IPLD/{tests,tools}` (pycache residue only),
  `repo-maintenance-automation/logs/` (empty). Root-owned files in a
  cadmies-owned repo. None of it is tracked; the repo is consistent. Cleanup
  is safe but is a worktree tidy, not a correctness issue.
- **Found (real):** `Scientific-Obsidian/` in CADMIES has no pointer telling
  a visitor the live vault moved. A reader could think the frozen copy is
  current. This session fixes it.
- **Found (real):** CADMIES's `vault-check.yml` workflow + local pre-commit
  hook still validate the frozen copy twice daily. Harmless but meaningless
  now, and the README badge (line 10) points at that workflow. Resolution:
  migrate the validator to the SO repo (where the vault lives), retire the
  CADMIES instance with a pointer commit, and fix the badge.
- **Found (small):** CADMIES's README and CONTRIBUTING reference
  `Scientific-Obsidian/` paths as if live — they should point to the new
  repo (README tree entry, the "Scientific Obsidian" line, the vault section,
  CONTRIBUTING's roadmap path).

## What We Did

### 1. Audit — first, always

Ran the full cross-check: file-list diff CADMIES `Scientific-Obsidian/`
vs SO repo tree; worktree cleanliness; git config/remote/key; protocol
version consistency. Read the validator (v1.4.0, ~700 lines), its config,
the pre-commit hook, both workflows, and the README surfaces. No surprises
beyond the above.

### 2. CADMIES pointer commit — the frozen copy explains itself

Added `Scientific-Obsidian/MOVED.md` at the top of the frozen vault tree:
plain pointer to Hierion-Scientific-Obsidian, a note that this copy is frozen
provenance up to the split (2026-12-20), and that the live record continues
in the new repo. Never edited anything else under the frozen tree.

### 3. CADMIES README + CONTRIBUTING — links to the living repo

- README tree + feature line: Scientific Obsidian entry now links to
  github.com/Project-Hierion/Hierion-Scientific-Obsidian.
- CONTRIBUTING roadmap path: now points at the SO repo.
- README vault-health badge: will be repointed once the validator lands in
  SO (step 5 below) — badge URL must match the workflow's new home.
- README "Repository Automation" paragraph: reworded for the new reality
  (validator lives with the vault; CADMIES no longer self-validates the vault).

### 4. CADMIES workflow + hook — retire the frozen-copy validation

- `.github/workflows/vault-check.yml`: removed from CADMIES (the validator
  moves to SO; the workflow was validating a frozen tree).
- local `.git/hooks/pre-commit`: removed (same reason).
- `repo-maintenance-automation/`: kept in place with a pointer note in
  automation-README.md — "validator relocated to Hierion-Scientific-Obsidian;
  this copy is the historical source." Kept, not deleted: history is record.

### 5. Validator relocation to SO (the real migration)

- Copied `validate_vault.py` + `config.yaml` into the SO repo under
  `repo-maintenance-automation/`.
- Retargeted config: `vault_root: "./"` (vault is at repo root in SO), and
  the `skip_folders` set. `reporting.output_dir` stays `logs/` → ignored in
  SO by its own `.gitignore` (generate one).
- Adapted paths in the validator (SCRIPT_DIR is now SO repo root).
- New SO workflow `.github/workflows/vault-check.yml` — twice-daily cron
  05:00Z / 17:00Z, pinned action SHAs (copied from the CADMIES original,
  same pins), plus a push trigger on the vault paths so a broken vault can't
  land silently (the original had push/PR triggers removed because of
  mid-session noise; in SO, vault commits are always whole and validated
  pre-commit anyway — decided to keep schedule-only to match the proven
  posture. Revisit if needed).
- Local pre-commit hook installed in the SO repo (same script, new path).
- README badge added to SO README; CADMIES badge removed.

### 6. Protocol fix — the validator path sentence

`00-Meta/Note-Taking-Protocol.md` (v1.5.0) says the validator lives in
"repo-maintenance-automation/ (migrating with the vault…)". After the
migration lands, that sentence becomes plain fact: validator in the SO repo
at `repo-maintenance-automation/`. Small edit, same version (no version bump
— the sentence already describes the target state; we just made it true).

## The Breakdown

- Nothing broke. The only friction was the audit itself: verifying "did the
  transplant lose anything" meant a file-list diff across two repos with
  quoting differences (git's C-style quoted paths for em-dash filenames).
  Solved with `git ls-files -z` + `tr` — the first naive diff showed 15
  phantom differences, all quoting, zero content.
- The worktree leftovers in SO (root-owned pycache dirs, empty dirs) are
  cosmetic. Cleaned: `Scientific-Obsidian/` empty dir removed, `CADMIES-IPLD`
  and `repo-maintenance-automation` residue removed (untracked, not in HEAD).
  No git history implicated.
- 404-or-quiet check: the CADMIES README badge line — if left pointing at a
  workflow that no longer exists, GitHub renders a "no status" badge. Fixed
  in the same pass.

## Decisions & Why

- **Validator goes where the vault is.** One vault, one repo, one validator.
  The frozen CADMIES copy keeps the old validator files as dark history
  (never deleted: archive discipline) but nothing runs them.
- **Schedule-only in SO, matching the proven CADMIES posture** (twice daily,
  no push trigger) — push-triggered validation caught notes mid-write and
  cried wolf (documented 2026-12-16). The pre-commit hook is the push-time
  gate.
- **MOVED.md, not a redirect in .gitignore or a footnote** — the frozen
  tree must tell its own story to anyone who lands in it.
- **No history rewrite, no force-push, no deletions of tracked content —
  again.** All changes are forward commits.

## Nuggets & Vibes

- "A frozen copy that doesn't say it's frozen is a lie waiting to happen."
- The audit rule held: verify before acting, and verification found the
  things the first pass missed — that's the job, not a failure.
- Validator relocation is a one-way door; take the config and the workflow
  and the hook and the badge together. A migrated validator with a stale
  badge is half a migration.

## Next Actions

- (This session) commit + push the CADMIES pointer/hygiene commit and the
  SO validator-migration commit; verify both GH Actions workflows parse.
- Watch next scheduled run (05:00Z) in SO — confirm the vault-health
  workflow goes green there.
- Deferred: CI-side cleanup of the cadmies cell scratch (old mirrors etc.),
  as noted in Session 074.
- Deferred: `[[ISO-standards-reference]]` spore — still unwritten.
