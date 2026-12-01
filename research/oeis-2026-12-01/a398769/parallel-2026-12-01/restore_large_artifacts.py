#!/usr/bin/env python3
"""Restore losslessly packaged certificates and verify every SHA-256.

Run from any working directory. Existing matching files are left alone;
different existing files are never overwritten. Python's standard library
is sufficient. The manifest records original bytes, not parsed JSON.
"""

from pathlib import Path
import hashlib
import json
import lzma


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / "large_artifacts/manifest.json").read_text())
    restored = 0
    for item in manifest["artifacts"]:
        target = root / item["path"]
        assert target.resolve().is_relative_to(root)
        if target.exists():
            data = target.read_bytes()
            if len(data) != item["bytes"] or digest(data) != item["sha256"]:
                raise SystemExit(f"Refusing to overwrite a different file: {target}")
            continue
        parts = []
        for part in item["parts"]:
            source = root / part["path"]
            assert source.resolve().is_relative_to(root)
            data = source.read_bytes()
            assert len(data) == part["bytes"] and digest(data) == part["sha256"]
            parts.append(data)
        data = lzma.decompress(b"".join(parts))
        assert len(data) == item["bytes"] and digest(data) == item["sha256"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        restored += 1
    print(json.dumps({"artifacts_verified": len(manifest["artifacts"]),
                      "files_restored": restored, "status": "verified"}))


if __name__ == "__main__":
    main()
