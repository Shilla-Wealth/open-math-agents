#!/usr/bin/env python3
"""Fresh-build audit of the finite auxiliary-budget refutation, not A398769."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


MATHLIB_REV = "0df444a360eaa60ab8c11dca51a86af692955474"
CANONICAL_SHA256 = "54c1921a4b2ef85893ea2779816cb83c4a0b9107ed1cb8406e1df34141be51d0"
NAMES = (
    "combined_budget_digits",
    "combined_budget_digit_statistics",
    "combined_budget_number_valuations",
    "combined_budget_sum_valuations",
    "combined_budget_primary_hypotheses",
    "combined_budget_inequality_fails",
    "combined_budget_original_hypothesis_fails",
    "combined_budget_universal_claim_false",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--lean", default="lean")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    repo, project = here.parents[5], args.project.resolve()
    output = (args.output or here).resolve()
    output.mkdir(parents=True, exist_ok=True)
    version = subprocess.check_output([args.lean, "--version"], text=True).strip()
    if "version 4.33.1," not in version:
        raise SystemExit("Wrong Lean version: " + version)
    manifest = json.loads((project / "lake-manifest.json").read_text())
    if next(p for p in manifest["packages"] if p["name"] == "mathlib")["rev"] != MATHLIB_REV:
        raise SystemExit("Wrong mathlib revision")
    canonical = repo / "statements/oeis-a398769.lean"
    if hashlib.sha256(canonical.read_bytes()).hexdigest() != CANONICAL_SHA256:
        raise SystemExit("Canonical statement changed")
    source = here / "CombinedBudgetCounterexample.lean"
    paths = [project / ".lake/build/lib/lean"]
    paths += [p / ".lake/build/lib/lean" for p in sorted((project / ".lake/packages").iterdir())]
    with tempfile.TemporaryDirectory(prefix="a398769-round5-") as name:
        build = Path(name)
        target = build / source.name
        shutil.copyfile(source, target)
        env = os.environ.copy()
        env["LEAN_PATH"] = os.pathsep.join(map(str, [build, *[p for p in paths if p.is_dir()]]))
        result = subprocess.run([args.lean, "-R", str(build), "-o",
                                 str(target.with_suffix(".olean")), str(target)],
                                env=env, capture_output=True, text=True, timeout=120)
    log = result.stdout + result.stderr
    (output / "combined-budget-compile.log").write_text(log)
    if result.returncode:
        print(log)
        raise SystemExit("Compilation failed")
    records = {}
    for theorem, raw in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", log):
        axioms = {a.strip() for a in raw.split(",") if a.strip()}
        if not axioms <= {"propext", "Classical.choice", "Quot.sound"}:
            raise SystemExit(f"Unexpected dependencies: {theorem}: {axioms}")
        records[theorem] = sorted(axioms)
    if set(records) != {"A398769.RoundFive." + name for name in NAMES}:
        raise SystemExit("Missing dependency report")
    report = {
        "status": "finite_auxiliary_budget_counterexample_kernel_checked",
        "lean_version": version, "mathlib_revision": MATHLIB_REV,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "canonical_sha256_verified": CANONICAL_SHA256,
        "theorem_axioms": records,
        "canonical_statement_changed": False,
        "original_target_proved": False,
        "original_target_disproved": False,
        "witness_fails_original_divisibility_kernel_checked": True,
        "auxiliary_universal_inequality_refuted": True,
        "witness": "933993337373333333397",
    }
    (output / "round5-formal-audit.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
