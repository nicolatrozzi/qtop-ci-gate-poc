#!/usr/bin/env python3
"""Minimal sample gate used by both GitHub Actions and GitLab CI."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample-dir", default="samples")
    parser.add_argument("--artifact-dir", default="artifacts/sample-gate")
    args = parser.parse_args()

    sample_dir = Path(args.sample_dir)
    artifact_dir = Path(args.artifact_dir)
    artifact_dir.mkdir(parents=True, exist_ok=True)

    expected = sample_dir / "expected.txt"
    content = expected.read_text(encoding="utf-8")
    ok = "sample: ok" in content

    (artifact_dir / "rendered.txt").write_text(content, encoding="utf-8")
    (artifact_dir / "summary.json").write_text(
        json.dumps({"sample": str(expected), "ok": ok}, indent=2) + "\n",
        encoding="utf-8",
    )

    print("sample-gate: %s" % ("ok" if ok else "failed"))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

