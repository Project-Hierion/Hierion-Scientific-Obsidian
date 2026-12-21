---
type: session
session: 076
date: 2026-12-21
status: Complete
tags: [llmdatahub, harvester, classifier, field-notes]
---

> ⚠️ RAW NOTE — Work in progress. May contain half-formed ideas, typos,
> unfiltered thoughts, and coded messages for fellow gardeners.
> For polished documentation, check Polished CADMIES or promote this note.

# Session 076 — 2026-12-21 — LLMDataHub Maintenace - TOOL bucket

Related: [[Session-071-2026-12-05-Harvest-20-21-Curation]],
[[Session-068-2026-11-22-to-2026-11-23-The-CERN-Clean-Room-Overhaul-on-LLMDataHub-and-Harvest-19]],
[[Session-062-2026-10-17-Harvester-Hardening-And-Harvest-7-Pruning]]

All timestamps Zulu.

## Soundtrack

The noise of a space heater.

## What We Did

One backlog item, one morning, one commit: the classifier's TOOL bucket
stopped being a junk drawer.

The wound was known since the harvester hardening sessions: any repo
with "platform" + "agent" in the description cleared the 0.75 threshold
as a TOOL regardless of what it actually was. Harvest-22 gave us the
receipts — megalinter (a linter), franken_node (a JS runtime), dbx (a
DB client), ehr-risk-framework (clinical stats) all reached the report
as tools.

The fix was not a tighter number but a relevance requirement: a
candidate can only win the tool bucket if it shows at least one LLM/ML
signal anywhere in name / description / topics. Then the keywords went
two-tier — generic software words (platform, framework, sdk, api, cli,
dashboard) score 0.1 instead of 0.3, while task-specific words
(inference, serving, quantization, fine-tuning, embedding) keep 0.3.
A gated tool gets its own threshold of 0.3, because the 0.75 bar is for
datasets and models and a real tool describes itself in one short
sentence ("Finetune and train LLMs 30x faster" scores 0.6, not 0.75).

Result: `classifier.py` v1.3.0 — the four false positives now land in
noise; sglang / vllm / lmdeploy / unsloth / dspy / litellm / ratel land
in tool (sglang had even been landing in *model*); four new regression
tests built from the real harvest-22 false positives. Commit `7772fe6`.

A small cleanup rode along: a stray blank line was splitting the 2025
tools table in TOOLS.md (the formatter's table walk stops at any
non-pipe line, so new rows would have inserted above it). One deletion,
commit `e4a54c2`.

## The Breakdown

- **The heredoc/quoting gremlin struck twice.** Piping a whole file into
  `ssh ... 'cat > file'` through nested single quotes mangled the payload
  and left a truncated file on the droplet; a second attempt with an
  in-shell `python3 - <<EOF` inside the ssh command broke on the inner
  quotes. What worked: send the content over ssh **stdin**
  (`ssh host 'cat > path' <<'EOF'` from the shell side). Same lesson as
  the files-not-pipes law, learned the hard way twice in one session.
- **Over-correcting the threshold on the first pass.** The first cut of
  the relevance gate dropped genuine tools (unsloth 0.6, dspy 0.7,
  litellm 0.4, ratel 0.3) below 0.75. The fix was not more keywords but
  a lower threshold for a gated tool — the gate does the filtering, the
  threshold only needs to catch noise.

## Decisions & Why

- **The gate, not the threshold, is the filter.** Adding LLM keywords was
  always floating around the backlog ("coefficient TOOL-bucket tuning");
  the actual defect was that the TOOL bucket had *no* relevance
  requirement at all. One gate beats a hundred keyword tweaks.
- **A tool's entry bar is 0.3 once gated.** Genuine tools write short,
  accurate descriptions; the archive is for them. The 0.75 bar stays
  where it belongs — datasets, models, papers.

## Nuggets & Vibes

- "The gate does the filtering; the threshold only catches noise."
- AI-induced frustration. lol =)
   
## Next Actions

- "M2 over-aggressive dedup" — still deferred from the earlier backlog.
