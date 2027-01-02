#!/usr/bin/env bash
# Run from the repository root with the formal/ Mathlib environment available.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../formal"
if [[ ${1:-} != --in-env ]]; then
  exec lake env bash "$here/check-agency.sh" --in-env
fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LEAN_PATH="$tmp:${LEAN_PATH:-}"
lean --version
sources=(AgencyLenses ControlRelevance AgencyFacets AgencyLensesTests GoalDirectedness GoalExamples)
for m in CorrectionHull DecisionInformation HullBridges HullTests "${sources[@]}"; do
  echo "Checking $m"
  lean --root="$here" -DwarningAsError=true -o "$tmp/$m.olean" "$here/$m.lean"
done
for m in "${sources[@]}"; do
  echo "import $m" >> "$tmp/Check.lean"
done
for m in "${sources[@]}"; do
  awk '/^namespace /{ns[++n]=$2}
       /^end /{n--}
       /^theorem /{printf "#print axioms ";for(i=1;i<=n;i++)printf "%s.",ns[i];print $2}' \
      "$here/$m.lean" >> "$tmp/Check.lean"
done
lean "$tmp/Check.lean" | tee "$tmp/report"
python3 - "$tmp/report" "$tmp/Check.lean" <<'PY'
import re,sys
report, requests = (open(f).read() for f in sys.argv[1:])
count = requests.count("#print axioms")
if count == 0 or report.count("axiom") != count:
    raise SystemExit("Incomplete axiom report")
for group in re.findall(r"depends on axioms:\s*\[([^\]]*)\]", report):
    unexpected = set(re.split(r",\s*", group)) - {"propext","Classical.choice","Quot.sound"}
    if unexpected:
        raise SystemExit(f"Unexpected dependencies: {unexpected}")
print(f"Checked {count} public theorems")
PY
