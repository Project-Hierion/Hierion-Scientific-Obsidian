# Repo Maintenance Automation

Tools that keep the Scientific Obsidian vault clean, consistent, and
cross-referenced. Relocated from the Hierion-CADMIES repository with the
vault after the 2026-12-20 repo split — the validator lives with the vault.

## validate_vault.py

The vault health checker (v1.4.0). Scans all markdown files in the vault and
reports on:

- Frontmatter consistency — missing YAML headers, missing required fields, invalid statuses
- Dead wikilinks — [[links]] that point to files that don't exist
- Missing sections — polished phase notes missing "What Changed" or "Why"
- Raw note banners — session notes without the required raw note warning
- Duplicate files — identical content in multiple locations
- Roadmap drift — phase note status doesn't match the roadmap
- Missing extensions — markdown files without .md suffix
- Orphan notes — informational: notes with zero inbound wikilinks

### Usage
Report only (safe, no changes)
```
python repo-maintenance-automation/validate_vault.py
```

Interactive fix mode (shows before/after, asks for confirmation)
```
python repo-maintenance-automation/validate_vault.py --fix
```

Auto-fix all safe issues (no prompts)
```
python repo-maintenance-automation/validate_vault.py --fix --yes
```

### Safety

- Every fix creates a timestamped backup in logs/backups/
- --fix mode shows before/after previews and asks for confirmation
- Content is never modified — only structural metadata

## config.yaml

Defines the rules for each document type. `vault_root: ../` — the vault lives
at the repository root. Update this when standards evolve.

## GitHub Action

A workflow at `.github/workflows/vault-check.yml` runs the validator on a
twice-daily schedule (05:00Z and 17:00Z) and on demand via workflow_dispatch.

## Logs

Ephemeral — gitignored (Generated-Artifact Law). Written under `logs/`:
- logs/vault_health_report.txt — latest validation report
- logs/vault_health_dashboard.html — human-readable dashboard
- logs/vault_health_trends.csv — trend snapshot, one line per run
- logs/backups/ — automatic backups created before any fix is applied
