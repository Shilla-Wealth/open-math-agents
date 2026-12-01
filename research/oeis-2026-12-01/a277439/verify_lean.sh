#!/usr/bin/env bash
# The pinned Formal Conjectures project and Mathlib dependencies must already
# be prepared. Put Lean 4.33.1 on PATH. Optional argument: project directory.
set -euo pipefail
proof_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo_dir=$(cd -- "$proof_dir/../../.." && pwd)
project_dir=${1:-"$repo_dir/.oma/formal-conjectures"}
case "$(lean --version)" in
  *"version 4.33.1,"*) ;;
  *) echo "This checkpoint requires Lean 4.33.1 on PATH." >&2; exit 2 ;;
esac
test -f "$project_dir/lakefile.toml"
mkdir -p "$project_dir/OMAStatements" \
  "$project_dir/OMAResearch/A277439" \
  "$project_dir/.lake/build/lib/lean/OMAStatements" \
  "$project_dir/.lake/build/lib/lean/OMAResearch/A277439"
cp "$repo_dir/statements/oeis-a277439.lean" \
  "$project_dir/OMAStatements/S_oeis_a277439.lean"
cd -- "$project_dir"
lake env lean -o .lake/build/lib/lean/OMAStatements/S_oeis_a277439.olean \
  OMAStatements/S_oeis_a277439.lean
for module in LargePrime ValuationKernel KernelParity GlobalValuation EfficientValuation ExtremalFamilies CofactorValuation; do
  cp "$proof_dir/$module.lean" "OMAResearch/A277439/$module.lean"
  lake env lean -o ".lake/build/lib/lean/OMAResearch/A277439/$module.olean" \
    "OMAResearch/A277439/$module.lean"
done
