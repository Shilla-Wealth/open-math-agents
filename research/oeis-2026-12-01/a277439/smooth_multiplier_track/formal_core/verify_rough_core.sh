#!/usr/bin/env bash
set -euo pipefail
proof_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
project_dir=${1:?Pass the prepared pinned Lean project directory}
lean_bin=${2:-lean}
output_dir=${3:-"$proof_dir/build"}
mkdir -p "$output_dir"
LEAN_PATH="$project_dir/.lake/build/lib/lean"
for package_lib in "$project_dir"/.lake/packages/*/.lake/build/lib/lean; do
  if [[ -d "$package_lib" ]]; then
    LEAN_PATH="$LEAN_PATH:$package_lib"
  fi
done
export LEAN_PATH
case "$("$lean_bin" --version)" in
  *"version 4.33.1,"*) ;;
  *) echo 'Requires Lean 4.33.1' >&2; exit 2 ;;
esac
"$lean_bin" -j1 -o "$output_dir/RoughMultiplierCore.olean" "$proof_dir/RoughMultiplierCore.lean"
