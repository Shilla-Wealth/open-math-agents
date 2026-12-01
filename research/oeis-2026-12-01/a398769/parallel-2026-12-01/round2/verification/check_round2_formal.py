#!/usr/bin/env python3
"""Compile the new bounded certificates and audit all theorem dependencies."""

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


MATHLIB_REV = "0df444a360eaa60ab8c11dca51a86af692955474"
CANONICAL_SHA256 = "54c1921a4b2ef85893ea2779816cb83c4a0b9107ed1cb8406e1df34141be51d0"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--lean", default="lean")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    repo = here.parents[5]
    output = (args.output or here).resolve()
    output.mkdir(parents=True, exist_ok=True)
    version = subprocess.check_output([args.lean, "--version"], text=True).strip()
    if "version 4.33.1," not in version:
        raise SystemExit(f"Unexpected Lean version: {version}")
    project = args.project.resolve()
    manifest = json.loads((project / "lake-manifest.json").read_text())
    mathlib = next(p for p in manifest["packages"] if p["name"] == "mathlib")
    if mathlib["rev"] != MATHLIB_REV:
        raise SystemExit(f"Unexpected mathlib revision: {mathlib['rev']}")
    canonical = repo / "statements/oeis-a398769.lean"
    if hashlib.sha256(canonical.read_bytes()).hexdigest() != CANONICAL_SHA256:
        raise SystemExit("Canonical target differs from the pinned checkpoint")
    sources = [here / "EdgeNineCertificates.lean", here / "CentralCertificates.lean"]
    paths = [project / ".lake/build/lib/lean"]
    paths += [p / ".lake/build/lib/lean" for p in sorted((project / ".lake/packages").iterdir())]
    logs = []
    source_records = []
    with tempfile.TemporaryDirectory(prefix="a398769-round2-") as name:
        build = Path(name)
        env = os.environ.copy()
        env["LEAN_PATH"] = os.pathsep.join(map(str, [build, *[p for p in paths if p.is_dir()]]))
        for source in sources:
            target = build / source.name
            shutil.copyfile(source, target)
            result = subprocess.run([args.lean, "-R", str(build), "-o",
                                     str(target.with_suffix(".olean")), str(target)],
                                    env=env, text=True, capture_output=True, timeout=120)
            text = result.stdout + result.stderr
            logs.append(source.name + "\n" + text + "\nEXIT " + str(result.returncode))
            filename = "edge-nine-compile.log" if source.name.startswith("Edge") else "central-compile.log"
            (output / filename).write_text(text)
            source_records.append({"source": source.name,
                                   "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                                   "exit_code": result.returncode})
            if result.returncode:
                (output / "round2-formal-check.log").write_text("\n".join(logs))
                print(text)
                raise SystemExit("Compilation failed; no successful audit recorded")
    log = "\n".join(logs)
    (output / "round2-formal-check.log").write_text(log)
    names = {"ten_order_mod_three_pow_thirty_six", "trailing_nine_root", "leading_nine_root",
             "trailing_nine_modular_exclusion", "leading_nine_modular_exclusion",
             "central_nine_root", "central_nine_modular_exclusion",
             "central_nine_required_precision_exclusion", "ten_order_mod_seven_pow_twenty_three",
             "central_five_root", "central_five_modular_exclusion",
             "central_five_required_precision_exclusion"}
    required = {"A398769.RoundTwo." + name for name in names}
    records = {}
    for theorem, raw in re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", log):
        axioms = {a.strip() for a in raw.split(",") if a.strip()}
        if not axioms <= ALLOWED_AXIOMS:
            raise SystemExit(f"Unexpected dependencies: {theorem}: {axioms}")
        records[theorem] = sorted(axioms)
    if set(records) != required:
        raise SystemExit(f"Unexpected dependency report set: {set(records)}")
    audit = {
        "status": "bounded modular exclusions kernel-checked",
        "lean_version": version,
        "mathlib_revision": MATHLIB_REV,
        "sources": source_records,
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "canonical_sha256_verified": CANONICAL_SHA256,
        "theorem_axioms": records,
        "source_imports_original_target": False,
        "analytic_logarithm_bound_formalized": False,
        "original_target_proved": False,
        "scope": "endpoint congruences below 10^15; central-9 required precision for 1<=j<10^14; central-5 required precision for 1<=j<10^16",
    }
    (output / "round2-formal-audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
