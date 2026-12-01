#!/usr/bin/env python3
"""Compile the auxiliary proofs and audit their transitive axioms.

Requires an already prepared mathlib v4.33.1 project. No network access,
source rewriting, additional assumptions, or native_decide is used.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time


MATHLIB_REV = "0df444a360eaa60ab8c11dca51a86af692955474"
CANONICAL_SHA256 = "54c1921a4b2ef85893ea2779816cb83c4a0b9107ed1cb8406e1df34141be51d0"
BASE_REDUCTION_SHA256 = "b8dc37465ad98690f6447c4e24a626e4218d3c38a8e6c4144d8c72ac5a91b1e1"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True,
                        help="Prepared Lean project with .lake/packages/mathlib")
    parser.add_argument("--lean", default="lean", help="Lean 4.33.1 executable")
    parser.add_argument("--output", type=Path,
                        help="Output directory for formal-check.log and formal-audit.json")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    repo = here.parents[4]
    project = args.project.resolve()
    output = (args.output or here).resolve()
    output.mkdir(parents=True, exist_ok=True)

    version = subprocess.check_output([args.lean, "--version"], text=True).strip()
    if "version 4.33.1," not in version:
        raise SystemExit(f"Expected Lean 4.33.1, got: {version}")
    manifest = json.loads((project / "lake-manifest.json").read_text())
    mathlib = next(p for p in manifest["packages"] if p["name"] == "mathlib")
    if mathlib["rev"] != MATHLIB_REV:
        raise SystemExit(f"Unexpected mathlib revision: {mathlib['rev']}")
    for relative, expected in [
        ("statements/oeis-a398769.lean", CANONICAL_SHA256),
        ("reductions/oeis-a398769.R1.lean", BASE_REDUCTION_SHA256),
    ]:
        actual = hashlib.sha256((repo / relative).read_bytes()).hexdigest()
        if actual != expected:
            raise SystemExit(f"Pinned checkpoint source changed: {relative}; got SHA-256 {actual}")

    sources = [
        (repo / "statements/oeis-a398769.lean", "OMAStatements/S_oeis_a398769.lean", "canonical statement"),
        (repo / "reductions/oeis-a398769.R1.lean", "OMAReductions/R_oeis_a398769_R1.lean", "upstream reduction"),
        (here.parent / "upstream/oeis-a398769.R1.H2.R1.lean", "OMAReductions/R_oeis_a398769_R1_H2_R1.lean", "upstream reduction"),
        (here / "Repetition.lean", "Repetition.lean", "proved auxiliary lemmas"),
        (here.parent / "theory/Growth.lean", "Growth.lean", "proved growth bound"),
        (here.parent / "theory/SparseFilters.lean", "SparseFilters.lean", "proved sparse-branch congruence filter"),
        (here / "RotationBounds.lean", "RotationBounds.lean", "proved necklace H1"),
        (here / "UpstreamBridge.lean", "UpstreamBridge.lean", "exact upstream type check and conditional reduction"),
    ]
    paths = [project / ".lake/build/lib/lean"]
    paths += [p / ".lake/build/lib/lean" for p in sorted((project / ".lake/packages").iterdir())]
    paths = [p for p in paths if p.is_dir()]
    records = []
    log_parts = []
    with tempfile.TemporaryDirectory(prefix="a398769-formal-") as build_name:
        build = Path(build_name)
        env = os.environ.copy()
        env["LEAN_PATH"] = os.pathsep.join(map(str, [build, *paths]))
        for source, module_path, role in sources:
            target = build / module_path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            started = time.monotonic()
            result = subprocess.run(
                [args.lean, "-R", str(build), "-o", str(target.with_suffix(".olean")), str(target)],
                env=env, text=True, capture_output=True, timeout=120,
            )
            text = result.stdout + result.stderr
            log_parts.append(f"MODULE {module_path}\nROLE {role}\n{text}\nEXIT {result.returncode}\n")
            records.append({
                "source": str(source.relative_to(repo)),
                "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                "role": role,
                "exit_code": result.returncode,
                "seconds": round(time.monotonic() - started, 4),
            })
            print(f"{module_path}: exit {result.returncode}", flush=True)
            if result.returncode:
                (output / "formal-check.log").write_text("\n".join(log_parts))
                print(text)
                raise SystemExit("Formal compilation failed; no successful audit recorded.")

    log = "\n".join(log_parts)
    axiom_records = {}
    for theorem, raw in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", log):
        axioms = {a.strip() for a in raw.split(",") if a.strip()}
        if not axioms <= ALLOWED_AXIOMS:
            raise SystemExit(f"Unexpected theorem dependency for {theorem}: {sorted(axioms)}")
        axiom_records[theorem] = sorted(axioms)
    required = {
        "A398769.Independent.no_proper_odd_repetition",
        "A398769.Independent.candidate_is_primitive",
        "A398769.Independent.necklace_filter_bound",
        "A398769.Independent.upstream_necklace_H1",
        "A398769.Independent.remaining_targets_suffice",
        "A398769.Independent.sparse_not_dvd_thirty_seven",
        "A398769.Independent.sparse_sum_not_dvd_thirty_seven",
    }
    if not required <= axiom_records.keys():
        raise SystemExit(f"Missing dependency reports: {sorted(required - axiom_records.keys())}")
    audit = {
        "status": "all listed auxiliary proofs compiled; original conjecture remains unproved",
        "lean_version": version,
        "mathlib_revision": MATHLIB_REV,
        "source_records": records,
        "theorem_axioms": axiom_records,
        "original_target_proved": False,
        "counterexample_found": False,
        "upstream_necklace_H1_proved": True,
        "canonical_statement_changed": False,
        "pinned_canonical_sha256_verified": CANONICAL_SHA256,
        "pinned_base_reduction_sha256_verified": BASE_REDUCTION_SHA256,
        "note": "The canonical source retains its upstream placeholder. No audited auxiliary theorem depends on sorryAx or the canonical main proof.",
    }
    (output / "formal-check.log").write_text(log)
    (output / "formal-audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(f"Audited {len(axiom_records)} theorem dependency lists; all use standard Lean axioms only.")


if __name__ == "__main__":
    main()
