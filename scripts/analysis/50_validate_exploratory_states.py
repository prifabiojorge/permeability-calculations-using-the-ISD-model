#!/usr/bin/env python3
"""Validate frozen exploratory-state inputs and final scientific outputs."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "analysis" / "exploratory_states"


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main() -> None:
    manifest = rows(PACKAGE / "01_inputs_frozen" / "plan2_input_manifest.tsv")
    for row in manifest:
        path = PACKAGE / row["frozen_relative_path"]
        if not path.is_file():
            raise RuntimeError(f"Missing frozen input: {path}")
        if digest(path) != row["public_sha256"]:
            raise RuntimeError(f"Frozen-input hash mismatch: {path.name}")
    matrix = rows(PACKAGE / "02_analysis_matrices" / "analysis_matrix_compound_window.tsv")
    assignments = rows(PACKAGE / "07_consensus_states" / "consensus_state_assignments.tsv")
    if len(matrix) != 138 or len(assignments) != 138:
        raise RuntimeError("Exploratory matrices must contain 138 compound-window rows")
    for name in ("Fig_P2_main_mechanistic_consensus.png", "Fig_P2_8_robustness_panel.png"):
        if not (PACKAGE / "09_figures" / name).is_file():
            raise RuntimeError(f"Missing supporting figure: {name}")
    print("ARCHITECT_EXPLORATORY_STATES=PASS")


if __name__ == "__main__":
    main()
