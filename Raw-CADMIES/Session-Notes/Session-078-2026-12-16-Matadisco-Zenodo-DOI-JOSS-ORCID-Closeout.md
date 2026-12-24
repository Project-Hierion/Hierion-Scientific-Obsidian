> ⚠️ RAW NOTE — Work in progress. May contain half-formed ideas, typos,
> unfiltered thoughts, and coded messages for fellow gardeners.
> For polished documentation, check Polished CADMIES or promote this note.

# Session 078 — 2026-12-16 — Matadisco Zenodo DOI, JOSS Paper, ORCID Closeout

Date: 2026-12-16 (Zulu). Field notes this session rides on:
2026-12-16T07:00Z (DOI landed) and 2026-12-16T16:30Z (closeout).

## What We Did

Big day in the Matadisco lane. The Zenodo deposit went LIVE at
2026-12-16T07:00Z — v1.0.0 of Project-Hierion/hierion-matadisco.
Concept DOI (all versions): 10.5281/zenodo.25293877. Version DOI
(this release): 10.5281/zenodo.25293878. Queued into Software Heritage,
indexed in OpenAIRE, linked to the GitHub release v1.0.0. The triangle
got wired later in the day: GitHub <-> Zenodo <-> ORCID.

Gardener-side edits on the deposit metadata, same session: ORCID
(0009-0000-8877-2731) on the author; related-identifier linking per
gardener discretion; copyright field deliberately skipped (gardener
choice, noted honestly).

JOSS lane: paper HM-JP-001 climbed versions fast — v1.0 at
2026-12-16T05:44Z, v1.1 superseded at 2026-12-16T07:15Z after the new
JOSS requirements note landed, and v1.2 came out of that assessed as
SUBMISSION-READY. But the gardener made the call: DEFER submission to
the earliest-safe date, 2027-01-31, because the 6-month public-history
window (public since 2026-07-31) only clears then. Interval use case:
spend it building the impact case — 636-concept bulk publication,
longitudinal relay data, external replication evidence.

Housekeeping that made the day work: JOSS account profile set (gardener,
@Hierion-Gardener). Matadisco venv shims repaired post-split; pdf
toolchain (python-markdown, weasyprint, pypdf) installed in the
matadisco .venv; md_to_pdf.py exporter built in cell scratch. 

ORCID record: hierion-matadisco v1.0.0 (DOI 10.5281/zenodo.25293878)
added as the first work on the record. Scholarly record, engaged.

## The Breakdown

The venv shims were broken after the 2026-12-20-era split work — had to
repair before the pdf toolchain could install. Cost some time but the
fix was clean once diagnosed. Also worth flagging: the new JOSS
requirements dropped mid-day and forced a v1.1 supersession within
hours of v1.0 — churn, but the churn is the process working.

## Decisions & Why

- Defer JOSS submission to 2027-01-31. Reason: the 6-month public-history
  window is a hard gate; submitting early risks rejection on a
  technicality we can simply wait out. Use the interval to build impact
  evidence instead.
- Skip the copyright field on Zenodo metadata. Reason: gardener choice,
  deliberate, recorded here so nobody "helpfully" adds it later.

## Nuggets & Vibes

The triangle is the vibe: GitHub, Zenodo, ORCID all pointing at each
other. One repo, one DOI, one scientist-identity. That is the organism
entering the scholarly record with its papers in order. Dormant until
the New Year, but it sleeps as a published thing.

Evidence trail: Zenodo deposit (DOIs above), GitHub release v1.0.0,
ORCID record 0009-0000-8877-2731, field notes 2026-12-16T07:00Z and
2026-12-16T16:30Z.

Related: [[Phase-86-Matadisco-Zenodo-DOI-JOSS-ORCID-Lane]]
