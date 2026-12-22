#!/usr/bin/env python3
"""Check bridge witnesses and warrant ownership.

1. `SpineModel.lean` exports one `*_independently_load_bearing` theorem per live
   bridge, plus the consistency and separation theorems. Bridges stated on
   systems must use `IndependentOfOthers`, so a witness cannot pass by setting
   its antecedent to `True`.
2. Every soundness axiom in `Evidence.lean` names the `MB*` row that owns it on
   an `Owner:` line in its docstring.

Stop rule: any missing theorem, wrong shape, or axiom without an owner fails the
check. Fix the Lean file, or remove the row here when a bridge is retired
(`docs/BRIDGES.md`).

Usage (from repo root or formal/):
    python3 scripts/check_spine_model.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FORMAL_ROOT = Path(__file__).resolve().parent.parent
SPINE_MODEL = FORMAL_ROOT / "AlignmentProofSpine" / "SpineModel.lean"
EVIDENCE = FORMAL_ROOT / "AlignmentProofSpine" / "Evidence.lean"

# Stated over the shared interpretation: all other bridges and warrants hold.
INTERPRETED = [
    "MB1", "MB3", "MB4", "MB4b", "MB5", "MB7a", "MB7b", "MB7c", "MB7d",
    "MB9", "MB10", "MB11",
]

# Own finite model: MB2 is a finite crux; MB6a/MB6b are about population steps.
# MB4a (theorem) and MB8 (retired) have no witness.
OWN_MODEL = [
    "MB2_independently_load_bearing",
    "MB6a_independently_load_bearing",
    "MB6b_independently_load_bearing",
    "s10_blanket_coherence_independently_load_bearing",
    "within_deployment_risk_tolerance_independently_load_bearing",
]

REQUIRED_OTHER = [
    "spine_axioms_consistent",
    "spine_axioms_nontrivial",
    "coverage_not_from_boundary_and_hidden_bound",
    "legitimacy_and_coverage_separate",
    "gate_and_recovery_separate",
]

THEOREM_RE = re.compile(r"^\s*theorem\s+(\w+)", re.MULTILINE)
SOUNDNESS_AXIOM_RE = re.compile(
    r"(?:/--(?P<doc>(?:(?!-/).)*)-/\s*)?^axiom\s+(?P<name>\w+_soundness)\b",
    re.MULTILINE | re.DOTALL,
)
OWNER_RE = re.compile(r"Owner:\s*`MB\d+[a-d]?`\s*\(warrant\)")


def main() -> int:
    for path in (SPINE_MODEL, EVIDENCE):
        if not path.is_file():
            print(f"ERROR: missing {path}", file=sys.stderr)
            return 1

    text = SPINE_MODEL.read_text(encoding="utf-8")
    found = set(THEOREM_RE.findall(text))
    problems: list[str] = []

    for bridge in INTERPRETED:
        name = f"{bridge}_independently_load_bearing"
        shape = rf"theorem\s+{name}\s*:\s*IndependentOfOthers\s+\.{bridge.lower()}\b"
        if name not in found:
            problems.append(f"missing theorem {name}")
        elif not re.search(shape, text):
            problems.append(f"{name} must state `IndependentOfOthers .{bridge.lower()}`")

    for name in OWN_MODEL + REQUIRED_OTHER:
        if name not in found:
            problems.append(f"missing theorem {name}")

    warrants = list(SOUNDNESS_AXIOM_RE.finditer(EVIDENCE.read_text(encoding="utf-8")))
    if not warrants:
        problems.append("no soundness axioms found in Evidence.lean")
    for match in warrants:
        if not OWNER_RE.search(match.group("doc") or ""):
            problems.append(f"{match.group('name')} has no `Owner:` line (Evidence.lean)")

    if problems:
        print("SpineModel check failed:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    print(
        f"SpineModel check passed ({len(INTERPRETED) + len(OWN_MODEL)} independence "
        f"witnesses, {len(REQUIRED_OTHER)} consistency and separation theorems, "
        f"{len(warrants)} owned warrants)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
