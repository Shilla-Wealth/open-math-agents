#!/usr/bin/env python3
"""Fresh-build audit of the unrestricted five-adic digit budget."""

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
    if hashlib.sha256((repo / "statements/oeis-a398769.lean").read_bytes()).hexdigest() != CANONICAL_SHA256:
        raise SystemExit("Canonical statement changed")
    source = here / "FiveAdicBudget.lean"
    paths = [project / ".lake/build/lib/lean"]
    paths += [p / ".lake/build/lib/lean" for p in sorted((project / ".lake/packages").iterdir())]
    with tempfile.TemporaryDirectory(prefix="a398769-round4-") as name:
        build = Path(name)
        target = build / source.name
        shutil.copyfile(source, target)
        env = os.environ.copy()
        env["LEAN_PATH"] = os.pathsep.join(map(str, [build, *[p for p in paths if p.is_dir()]]))
        result = subprocess.run([args.lean, "-R", str(build), "-o",
                                 str(target.with_suffix(".olean")), str(target)],
                                env=env, capture_output=True, text=True, timeout=120)
    log = result.stdout + result.stderr
    (output / "five-adic-compile.log").write_text(log)
    if result.returncode:
        print(log)
        raise SystemExit("Compilation failed")
    expected = {
        "A398769.RoundFour.word_not_dvd_five_pow_nine",
        "A398769.RoundFour.digits_not_dvd_five_pow_nine",
        "A398769.RoundFour.digits_five_valuation_le_eight",
        "A398769.RoundFour.five_pow_count_dvd_prod",
        "A398769.RoundFour.digit_sum_five_power_budget",
        "A398769.RoundFour.digit_sum_five_valuation_budget",
        "A398769.RoundFour.candidate_five_valuation_budget",
    }
    records = {}
    for theorem, raw in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", log):
        axioms = {a.strip() for a in raw.split(",") if a.strip()}
        if not axioms <= {"propext", "Classical.choice", "Quot.sound"}:
            raise SystemExit(f"Unexpected dependencies: {theorem}: {axioms}")
        records[theorem] = sorted(axioms)
    if set(records) != expected:
        raise SystemExit("Missing dependency report")
    report = {"status": "unrestricted_five_adic_budget_kernel_checked",
              "lean_version": version, "mathlib_revision": MATHLIB_REV,
              "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "canonical_sha256_verified": CANONICAL_SHA256,
              "theorem_axioms": records, "original_target_proved": False,
              "length_bound_assumed": False,
              "canonical_counterexample_bridge_formalized": True}
    (output / "round4-formal-audit.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
