#!/usr/bin/env python3
"""Independent release gate for the CNFD processed-data package."""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TEXT_SUFFIXES = {".md", ".py", ".json", ".cff", ".txt", ".itp", ".top", ".mdp", ".tsv", ".dat", ".xvg", ".yaml", ".yml", ".ps1"}
FORBIDDEN_EXTENSIONS = {".xtc", ".trr", ".cpt", ".edr", ".tpr", ".gbw", ".hess", ".engrad"}
FORBIDDEN_TERMS = (
    "JCIM Submission Package",
    "Journal of Chemical Information and Modeling",
    "RESP charges derived",
    "GAFF",
    "256 (128 per leaflet)",
    "~170,000",
    "3000 kJ",
    "z = -2 to +5",
    "0.1234 cm/s",
)


def fail(message: str) -> None:
    raise RuntimeError(message)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def parse_key_values(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.split(";", 1)[0].strip()
        if "=" in line:
            key, value = (part.strip() for part in line.split("=", 1))
            values[key] = value
    return values


def topology_atoms_and_charge(path: Path) -> tuple[int, float]:
    active = False
    atoms: list[float] = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if re.fullmatch(r"\[\s*atoms\s*\]", line):
            active = True
            continue
        if active and line.startswith("["):
            break
        if active and line and not line.startswith(";"):
            fields = line.split(";", 1)[0].split()
            if len(fields) >= 7:
                atoms.append(float(fields[6]))
    return len(atoms), sum(atoms)


def molecules(path: Path) -> dict[str, int]:
    active = False
    output: dict[str, int] = {}
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.split(";", 1)[0].strip()
        if re.fullmatch(r"\[\s*molecules\s*\]", line):
            active = True
            continue
        if active and line.startswith("["):
            break
        if active and line:
            fields = line.split()
            if len(fields) >= 2:
                output[fields[0]] = int(fields[1])
    return output


def check_contract(contract: dict[str, object]) -> None:
    release = contract["release"]
    if release["version"] != "2.0.1":
        fail("Release contract version must be 2.0.1")
    if "Free-Energy and Position-Dependent Diffusion Profiles" not in release["title"]:
        fail("Release title is not the frozen manuscript title")
    print("ARCHITECT_CONTRACT=PASS")


def check_system(contract: dict[str, object]) -> None:
    system = contract["system"]
    atom_count = int((ROOT / "inputs" / "structures" / "cnfd_system_window23.gro").read_text(encoding="utf-8", errors="replace").splitlines()[1].strip())
    if atom_count != system["total_atoms"]:
        fail(f"GRO atom count {atom_count} != contract {system['total_atoms']}")
    atoms, charge = topology_atoms_and_charge(ROOT / "inputs" / "topologies" / "toppar" / "CNF.itp")
    if atoms != system["cnfd_atoms"] or abs(charge - system["cnfd_net_charge"]) > 1.0e-6:
        fail(f"CNF topology mismatch: atoms={atoms}, charge={charge}")
    expected = {"CNF": 1, **system["lipids"], "POT": system["potassium"], "CLA": system["chloride"], "TIP3": system["tip3_water"]}
    observed = molecules(ROOT / "inputs" / "topologies" / "topol.top")
    if observed != expected:
        fail(f"Topology molecule table mismatch: {observed}")
    print("ARCHITECT_TOPOLOGY=PASS")


def check_protocol(contract: dict[str, object]) -> None:
    protocol = contract["protocol"]
    values = parse_key_values(ROOT / "inputs" / "gromacs" / "template_prod_steus.mdp")
    expected = {
        "dt": "0.002",
        "nsteps": "5000000",
        "nstexpanded": "1000",
        "sim-temp-low": str(protocol["temperature_low_k"]),
        "sim-temp-high": str(protocol["temperature_high_k"]),
        "pull-coord1-k": str(int(protocol["pull_k_kj_mol_nm2"])),
        "pull-group2-name": "CNF",
    }
    for key, value in expected.items():
        if values.get(key) != value:
            fail(f"MDP mismatch for {key}: {values.get(key)!r} != {value!r}")
    ladder = values.get("temperature-lambdas", "").split()
    if len(ladder) != protocol["temperature_states"]:
        fail("Unexpected simulated-tempering ladder")
    print("ARCHITECT_PROTOCOL=PASS")


def check_canonical_numbers(contract: dict[str, object]) -> None:
    with tempfile.TemporaryDirectory(prefix="cnfd_release_") as temp:
        temp_dir = Path(temp)
        commands = (
            [sys.executable, str(ROOT / "scripts" / "analysis" / "30_calculate_peff.py"), "--output", str(temp_dir / "peff.tsv")],
            [sys.executable, str(ROOT / "scripts" / "analysis" / "40_reviewer_metric_audit.py"), "--output", str(temp_dir / "metrics.tsv")],
        )
        for command in commands:
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            if result.returncode:
                fail(result.stdout + result.stderr)
        peff = {row["method"]: float(row["peff_cm_s"]) for row in read_tsv(temp_dir / "peff.tsv")}
        cnfd = contract["cnfd"]
        if abs(peff["numerical_acf_primary"] - cnfd["peff_primary_cm_s"]) > 1.0e-8:
            fail("Primary P_eff does not match contract")
        if abs(peff["biexponential_pacf_sensitivity"] - cnfd["peff_pacf_sensitivity_cm_s"]) > 1.0e-8:
            fail("PACF sensitivity P_eff does not match contract")
    print("ARCHITECT_NUMERICS=PASS")


def check_comparators() -> None:
    base = ROOT / "data" / "comparators"
    required = (
        "harmonized_permeability_results.tsv",
        "pbc_aware_compound_window_summary.tsv",
        "pbc_aware_replica_window_summary.tsv",
        "lap_pmf_bulk_normalized.tsv",
        "plu_pmf_bulk_normalized.tsv",
    )
    for name in required:
        if not (base / name).is_file():
            fail(f"Missing comparator artifact: {name}")
    if len(read_tsv(base / "pbc_aware_compound_window_summary.tsv")) != 138:
        fail("Compound-window comparator summary must contain 138 rows")
    if len(read_tsv(base / "pbc_aware_replica_window_summary.tsv")) != 414:
        fail("Replica-window comparator summary must contain 414 rows")
    exploratory = ROOT / "analysis" / "exploratory_states"
    if len(read_tsv(exploratory / "02_analysis_matrices" / "analysis_matrix_compound_window.tsv")) != 138:
        fail("Exploratory compound matrix must contain 138 rows")
    for figure in ("Fig_P2_main_mechanistic_consensus.png", "Fig_P2_8_robustness_panel.png"):
        if not (exploratory / "09_figures" / figure).is_file():
            fail(f"Missing exploratory supporting figure: {figure}")
    print("ARCHITECT_COMPARATORS=PASS")


def check_lipid_specific() -> None:
    base = ROOT / "data" / "lipid_specific"
    required = (
        "cnfd_atom_group_contact_matrix.tsv",
        "cnfd_conditional_minimum_distance_distributions.tsv",
        "cnfd_contact_persistence_anchor_windows.tsv",
        "cnfd_contact_survival.tsv",
        "cnfd_lipid_enrichment_replica_window.tsv",
        "cnfd_lipid_enrichment_summary.tsv",
        "cnfd_lipid_hbond_summary.tsv",
        "cnfd_lipid_specific_gate.tsv",
        "cnfd_lipid_specific_sensitivity.tsv",
    )
    for name in required:
        if not (base / name).is_file():
            fail(f"Missing lipid-specific artifact: {name}")

    enrichment = read_tsv(base / "cnfd_lipid_enrichment_replica_window.tsv")
    if len(enrichment) != 3 * 46 * 4:
        fail(f"Unexpected lipid-specific replica-window row count: {len(enrichment)}")
    replicas = {int(row["replica"]) for row in enrichment}
    windows = {int(row["window"]) for row in enrichment}
    species = {row["species"] for row in enrichment}
    if replicas != {1, 2, 3} or windows != set(range(46)):
        fail("Lipid-specific enrichment must cover three replicas and 46 windows")
    if species != {"POPC", "POPE", "CHL1", "PSM"}:
        fail(f"Unexpected lipid species: {sorted(species)}")

    gate = read_tsv(base / "cnfd_lipid_specific_gate.tsv")
    if len(gate) != 4 or any(row["specific_association_gate"] != "False" for row in gate):
        fail("Published lipid-specific gate must retain the audited NOT_DEMONSTRATED result")
    report = (base / "cnfd_lipid_specific_gate_report.md").read_text(encoding="utf-8")
    if "ARCHITECT_SPECIFIC_ASSOCIATION=NOT_DEMONSTRATED" not in report:
        fail("Lipid-specific gate report is inconsistent with the machine-readable result")

    figures = ROOT / "figures" / "supplementary"
    for name in (
        "Figure_S9_CNFD_lipid_specific_contacts.png",
        "CNFD_lipid_contact_survival_diagnostic.png",
        "CNFD_atom_group_contact_heatmap.png",
    ):
        if not (figures / name).is_file():
            fail(f"Missing lipid-specific figure: {name}")
    print("ARCHITECT_LIPID_SPECIFIC=PASS")


def check_hygiene() -> None:
    files = [path for path in ROOT.rglob("*") if path.is_file() and ".git" not in path.parts]
    too_large = [path.relative_to(ROOT) for path in files if path.stat().st_size > 25 * 1024 * 1024]
    forbidden_files = [path.relative_to(ROOT) for path in files if path.suffix.lower() in FORBIDDEN_EXTENSIONS]
    if too_large:
        fail(f"Files exceed 25 MiB: {too_large}")
    if forbidden_files:
        fail(f"Forbidden raw simulation files: {forbidden_files}")
    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if re.search(r"(?:ghp|gho)_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]+", text):
            fail(f"Credential-like token in {path.relative_to(ROOT)}")
        if re.search(r"[A-Za-z]:\\|/home/users/", text):
            fail(f"Machine-specific absolute path in {path.relative_to(ROOT)}")
        for term in FORBIDDEN_TERMS:
            if term in text:
                fail(f"Legacy claim {term!r} in {path.relative_to(ROOT)}")
    if len(list((ROOT / "figures" / "main").glob("*.png"))) != 4:
        fail("Exactly four main figure PNGs are required")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    if "10.5281/zenodo.19422534" not in readme or "10.5281/zenodo.21344010" not in readme:
        fail("Concept or version-specific DOI is missing from README")
    if "10.5281/zenodo.21344010" not in citation:
        fail("Version-specific DOI is missing from citation metadata")
    print("ARCHITECT_HYGIENE=PASS")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path, default=ROOT / "metadata" / "release_contract.json")
    args = parser.parse_args()
    contract = json.loads(args.contract.read_text(encoding="utf-8"))
    check_contract(contract)
    check_system(contract)
    check_protocol(contract)
    check_canonical_numbers(contract)
    check_comparators()
    check_lipid_specific()
    check_hygiene()
    print("ARCHITECT_RELEASE=PASS")


if __name__ == "__main__":
    main()
