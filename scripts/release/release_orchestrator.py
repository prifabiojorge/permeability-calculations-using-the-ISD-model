#!/usr/bin/env python3
"""Prepare a deterministic manifest after the independent release gate passes."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=ROOT / "metadata" / "FILE_MANIFEST.sha256")
    args = parser.parse_args()
    manifest = args.manifest.resolve()

    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validation" / "validate_repository.py")],
        cwd=ROOT,
        text=True,
    )
    if result.returncode:
        raise SystemExit(result.returncode)

    rows: list[str] = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or path.resolve() == manifest:
            continue
        rows.append(f"{sha256(path)}  {path.relative_to(ROOT).as_posix()}")
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"ORCHESTRATOR_MANIFEST=PASS files={len(rows)} output={manifest}")


if __name__ == "__main__":
    main()
