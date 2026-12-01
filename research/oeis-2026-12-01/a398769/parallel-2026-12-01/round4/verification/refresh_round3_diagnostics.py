#!/usr/bin/env python3
"""Re-audit final round-three data without modifying its frozen files."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    here = Path(__file__).resolve().parent
    round3 = here.parents[1] / "round3"
    source = round3 / "verification"
    with tempfile.TemporaryDirectory(prefix="a398769-r3-final-audit-") as name:
        temporary = Path(name)
        checker = temporary / "verification"
        checker.mkdir()
        for filename in ("audit_diagnostics.py", "coprime-lifts.json"):
            shutil.copyfile(source / filename, checker / filename)
        (temporary / "computation").symlink_to(round3 / "computation", target_is_directory=True)
        subprocess.run([sys.executable, str(checker / "audit_diagnostics.py")], check=True)
        report = json.loads((checker / "diagnostics-independent-audit.json").read_text())
    report["refresh_reason"] = (
        "The final carry-milp-full-five-results.json added raw status and full suffix fields; "
        "this audit rechecks the final bytes without changing the frozen earlier audit."
    )
    report["earlier_audit_sha256"] = hashlib.sha256(
        (source / "diagnostics-independent-audit.json").read_bytes()).hexdigest()
    report["refresh_script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (here / "round3-diagnostics-final-audit.json").write_text(json.dumps(report, indent=2)+"\n")


if __name__ == "__main__":
    main()
