#!/usr/bin/env python3
"""
File: build_vault_stats.py
Tool: Scientific Obsidian Vault Stats Builder
Version: 1.0.0
System: Scientific-Obsidian / repo-maintenance-automation
Status: ACTIVE
License: AGPLv3 with Commons Clause

Purpose: Builds vault-stats.json at the repository root — the live numbers
         read by the README shields.io badges.

         Single source of truth is the vault tree itself (markdown file
         counts). No network access, no dependencies, writes exactly one file.

         Output (vault-stats.json):
           schema    "scientific-obsidian-stats/1.0"
           generated UTC timestamp, ISO 8601 (YYYY-MM-DDTHH:MM:SSZ)
           notes     all markdown files in the vault (excluding .git)
           polished  notes under Polished-CADMIES/
           raw       notes under Raw-CADMIES/
           phases    Phase-*.md files under Polished-CADMIES/03-Development/
           sessions  Session-*.md files under Raw-CADMIES/Session-Notes/
           sops      markdown files under SOPs/

Usage:
    python repo-maintenance-automation/build_vault_stats.py
    python repo-maintenance-automation/build_vault_stats.py --check

Version History:
  v1.0.0 (2026-12-28): Initial release.
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

VERSION = "1.0.0"

SCRIPT_DIR = Path(__file__).resolve().parent
VAULT_ROOT = SCRIPT_DIR.parent
STATS_JSON = VAULT_ROOT / "vault-stats.json"


def _md_files(root):
    """All markdown files under root, excluding .git."""
    return [p for p in root.rglob("*.md") if ".git" not in p.parts]


def build_stats(vault=VAULT_ROOT):
    """Count the vault tree."""
    notes = _md_files(vault)
    polished = [p for p in notes if "Polished-CADMIES" in p.parts]
    raw = [p for p in notes if "Raw-CADMIES" in p.parts]
    sops = [p for p in notes if "SOPs" in p.parts]
    phases = [p for p in polished if p.name.startswith("Phase-")]
    sessions = [p for p in raw if p.name.startswith("Session-")]

    return {
        "schema": "scientific-obsidian-stats/1.0",
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "notes": len(notes),
        "polished": len(polished),
        "raw": len(raw),
        "phases": len(phases),
        "sessions": len(sessions),
        "sops": len(sops),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build vault-stats.json from the vault tree")
    ap.add_argument("--check", action="store_true",
                    help="verify vault-stats.json is current; do not write")
    args = ap.parse_args(argv)

    stats = build_stats()

    # Drop the volatile timestamp before comparing: counts are the contract,
    # "generated" is bookkeeping. Without this, every CI run would re-commit
    # an identical stats file with a fresh timestamp.
    COUNT_KEYS = ("notes", "polished", "raw", "phases", "sessions", "sops")

    if args.check:
        if not STATS_JSON.exists():
            print("vault-stats.json missing (out of date)")
            return 1
        with open(STATS_JSON, "r", encoding="utf-8") as f:
            current = json.load(f)
        keys = COUNT_KEYS
        if all(current.get(k) == stats[k] for k in keys):
            print("vault-stats.json is current")
            return 0
        print("vault-stats.json out of date")
        for k in keys:
            if current.get(k) != stats[k]:
                print(f"  {k}: current={current.get(k)} built={stats[k]}")
        return 1

    if STATS_JSON.exists():
        try:
            with open(STATS_JSON, "r", encoding="utf-8") as f:
                current = json.load(f)
            if all(current.get(k) == stats[k] for k in COUNT_KEYS):
                print("vault-stats.json counts unchanged; leaving file untouched")
                return 0
        except (json.JSONDecodeError, OSError):
            pass

    with open(STATS_JSON, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)
        f.write("\n")

    print(f"Wrote {STATS_JSON}")
    print("  " + " ".join(f"{k}={stats[k]}" for k in
                          ("notes", "polished", "raw", "phases", "sessions", "sops")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
