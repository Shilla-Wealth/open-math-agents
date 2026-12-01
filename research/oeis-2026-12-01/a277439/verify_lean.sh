#!/usr/bin/env bash
# The pinned Formal Conjectures project and Mathlib dependencies must already
# be prepared. Put Lean 4.33.1 on PATH. Optional arguments: project directory,
# then one module to rebuild using the already checked, identical prerequisites.
# Optional third argument --direct uses the prepared package library paths
# without starting Lake. It still runs the same pinned Lean kernel checks.
set -euo pipefail
proof_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo_dir=$(cd -- "$proof_dir/../../.." && pwd)
project_dir=${1:-"$repo_dir/.oma/formal-conjectures"}
project_dir=$(cd -- "$project_dir" && pwd)
selected_module=${2:-}
case "${3:-}" in
  ""|--direct) ;;
  *) echo "Unknown compiler mode: $3" >&2; exit 2 ;;
esac
lean_runner=(lake env lean)
if [[ "${3:-}" == --direct ]]; then
  LEAN_PATH="$project_dir/.lake/build/lib/lean"
  for package_lib in "$project_dir"/.lake/packages/*/.lake/build/lib/lean; do
    if [[ -d "$package_lib" ]]; then
      LEAN_PATH="$LEAN_PATH:$package_lib"
    fi
  done
  export LEAN_PATH
  lean_runner=(lean)
fi
modules=(LargePrime ValuationKernel KernelParity GlobalValuation EfficientValuation ExtremalFamilies CofactorValuation PrimeSquareValuation DivisorClosure)
if [[ -n "$selected_module" ]]; then
  recognized=false
  for module in "${modules[@]}"; do
    if [[ "$module" == "$selected_module" ]]; then
      recognized=true
      break
    fi
    cmp -- "$proof_dir/$module.lean" "$project_dir/OMAResearch/A277439/$module.lean"
    test -s "$project_dir/.lake/build/lib/lean/OMAResearch/A277439/$module.olean"
  done
  if [[ "$recognized" != true ]]; then
    echo "Unknown proof module: $selected_module" >&2
    exit 2
  fi
fi
case "$(lean --version)" in
  *"version 4.33.1,"*) ;;
  *) echo "This checkpoint requires Lean 4.33.1 on PATH." >&2; exit 2 ;;
esac
test -f "$project_dir/lakefile.toml"
mkdir -p "$project_dir/OMAStatements" \
  "$project_dir/OMAResearch/A277439" \
  "$project_dir/.lake/build/lib/lean/OMAStatements" \
  "$project_dir/.lake/build/lib/lean/OMAResearch/A277439"
if [[ -n "$selected_module" ]]; then
  cmp -- "$repo_dir/statements/oeis-a277439.lean" \
    "$project_dir/OMAStatements/S_oeis_a277439.lean"
  test -s "$project_dir/.lake/build/lib/lean/OMAStatements/S_oeis_a277439.olean"
else
  cp "$repo_dir/statements/oeis-a277439.lean" \
    "$project_dir/OMAStatements/S_oeis_a277439.lean"
fi
cd -- "$project_dir"
if [[ -z "$selected_module" ]]; then
  "${lean_runner[@]}" -o .lake/build/lib/lean/OMAStatements/S_oeis_a277439.olean \
    OMAStatements/S_oeis_a277439.lean
  test -s .lake/build/lib/lean/OMAStatements/S_oeis_a277439.olean
fi
for module in "${modules[@]}"; do
  if [[ -n "$selected_module" && "$module" != "$selected_module" ]]; then
    continue
  fi
  cp "$proof_dir/$module.lean" "OMAResearch/A277439/$module.lean"
  "${lean_runner[@]}" -j1 -o ".lake/build/lib/lean/OMAResearch/A277439/$module.olean" \
    "OMAResearch/A277439/$module.lean"
  test -s ".lake/build/lib/lean/OMAResearch/A277439/$module.olean"
done
