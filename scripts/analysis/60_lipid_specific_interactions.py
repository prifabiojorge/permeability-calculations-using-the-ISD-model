#!/usr/bin/env python3
"""PBC-aware lipid-specific interaction analysis for CNFD ST-eUS trajectories."""
from __future__ import annotations

import argparse
import csv
import math
import pathlib
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

try:
    import MDAnalysis as mda
    from MDAnalysis.lib.distances import capped_distance, minimize_vectors
except ModuleNotFoundError:
    mda = None
    capped_distance = None
    minimize_vectors = None


LIPID_NAMES = ("POPC", "POPE", "CHL1", "PSM")
MEMBRANE = "resname " + " ".join(LIPID_NAMES)
DEFAULT_PBCATOM = 10303
CONTACT_CUTOFFS_A = (4.0, 4.5, 5.0)
AVAILABILITY_CUTOFFS_A = (10.0, 12.0, 15.0)
PROFILE_FIELDS = [
    "compound", "replica", "window", "segment", "frame", "time_ps",
    "z_nm", "species", "contact_0p40", "contact_0p45", "contact_0p50",
    "available_1p00", "available_1p20", "available_1p50", "hbond_count",
    "cnf_ether__lipid_polar", "cnf_carbonyl__lipid_polar",
    "cnf_scaffold__lipid_carbon", "cnf_oxygen__cholesterol_oh",
    "cnf_oxygen__psm_amide_oh", "cnf_oxygen__pope_amino",
]
EPISODE_FIELDS = ["compound", "replica", "window", "segment", "species", "lipid_resindex", "start_ps", "end_ps", "duration_ps"]
DISTANCE_FIELDS = ["compound", "replica", "window", "segment", "frame", "time_ps", "z_nm", "species", "minimum_distance_nm"]


def fail(message: str) -> None:
    print(f"ARCHITECT_GATE=FAIL: {message}", file=sys.stderr, flush=True)
    raise SystemExit(2)


def manifest_rows(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def resolve_tpr(root: pathlib.Path, number: int) -> pathlib.Path:
    for name in (f"umbrella_prod_{number}.tpr", f"umbrella_equil_{number}.tpr"):
        candidate = root / name
        if candidate.is_file():
            return candidate
    fail(f"window {number}: no canonical TPR in {root}")


def resolve_xtcs(root: pathlib.Path, number: int) -> list[pathlib.Path]:
    paths = [root / f"umbrella_prod_{number}.xtc", root / f"umbrella_prod_{number}_part2.xtc"]
    for path in paths:
        if not path.is_file():
            fail(f"window {number}: missing {path.name}")
    return paths


def heavy(group):
    return group[group.masses > 2.0]


def pbc_center_of_mass(group, box: np.ndarray, reference: np.ndarray) -> np.ndarray:
    vectors = minimize_vectors(group.positions - reference, box)
    masses = group.masses.astype(float)
    if not np.isfinite(masses).all() or masses.sum() <= 0:
        fail("invalid masses in PBC-aware COM")
    return reference + np.einsum("i,ij->j", masses, vectors) / masses.sum()


def species_resindices(membrane) -> dict[str, np.ndarray]:
    return {name: np.unique(membrane.select_atoms(f"resname {name}").resindices) for name in LIPID_NAMES}


def minimum_residue_distances(solute_heavy, membrane_heavy, box: np.ndarray) -> dict[int, float]:
    pairs, distances = capped_distance(
        solute_heavy.positions, membrane_heavy.positions, max(AVAILABILITY_CUTOFFS_A),
        box=box, return_distances=True,
    )
    result: dict[int, float] = {}
    for pair, distance in zip(pairs, distances):
        residx = int(membrane_heavy.resindices[pair[1]])
        previous = result.get(residx)
        if previous is None or distance < previous:
            result[residx] = float(distance)
    return result


def atom_group(atom, solute: bool) -> str:
    name = atom.name.upper()
    if solute:
        if name == "O1":
            return "ether"
        if name in {"O2", "O3"}:
            return "carbonyl"
        return "scaffold" if name.startswith("C") else "other"
    resname = atom.resname
    if resname == "CHL1" and name in {"O3", "H3'"}:
        return "cholesterol_oh"
    if resname == "PSM" and name in {"NF", "HNF", "O3", "HO3"}:
        return "psm_amide_oh"
    if resname == "POPE" and name in {"N", "HN1", "HN2", "HN3"}:
        return "pope_amino"
    if name in {"O11", "O12", "O13", "O14", "N"}:
        return "polar"
    if name.startswith("C"):
        return "carbon"
    return "other"


def chemical_contact_counts(solute_heavy, membrane_heavy, box: np.ndarray) -> dict[str, dict[str, int]]:
    pairs = capped_distance(solute_heavy.positions, membrane_heavy.positions, 4.5, box=box, return_distances=False)
    counts = {name: defaultdict(int) for name in LIPID_NAMES}
    for a, b in pairs:
        sa, la = solute_heavy[a], membrane_heavy[b]
        sg, lg = atom_group(sa, True), atom_group(la, False)
        species = la.resname
        if lg == "polar" and sg == "ether":
            counts[species]["cnf_ether__lipid_polar"] += 1
        if lg == "polar" and sg == "carbonyl":
            counts[species]["cnf_carbonyl__lipid_polar"] += 1
        if lg == "carbon" and sg == "scaffold":
            counts[species]["cnf_scaffold__lipid_carbon"] += 1
        if lg == "cholesterol_oh" and sg in {"ether", "carbonyl"}:
            counts[species]["cnf_oxygen__cholesterol_oh"] += 1
        if lg == "psm_amide_oh" and sg in {"ether", "carbonyl"}:
            counts[species]["cnf_oxygen__psm_amide_oh"] += 1
        if lg == "pope_amino" and sg in {"ether", "carbonyl"}:
            counts[species]["cnf_oxygen__pope_amino"] += 1
    return counts


def donor_pairs(membrane) -> list[tuple[str, object, object]]:
    definitions = {
        "POPE": (("N", "HN1"), ("N", "HN2"), ("N", "HN3")),
        "PSM": (("NF", "HNF"), ("O3", "HO3")),
        "CHL1": (("O3", "H3'"),),
    }
    result = []
    for species, pairs in definitions.items():
        for residue in membrane.residues:
            if residue.resname != species:
                continue
            names = {atom.name: atom for atom in residue.atoms}
            for donor_name, hydrogen_name in pairs:
                if donor_name in names and hydrogen_name in names:
                    result.append((species, names[donor_name], names[hydrogen_name]))
    return result


def hbond_counts(acceptors, donors, box: np.ndarray) -> dict[str, int]:
    counts = {name: 0 for name in LIPID_NAMES}
    for species, donor, hydrogen in donors:
        dh = minimize_vectors(donor.position - hydrogen.position, box)
        for acceptor in acceptors:
            ha = minimize_vectors(acceptor.position - hydrogen.position, box)
            da = minimize_vectors(acceptor.position - donor.position, box)
            if np.linalg.norm(da) > 3.5:
                continue
            denom = np.linalg.norm(dh) * np.linalg.norm(ha)
            if denom <= 0:
                continue
            angle = math.degrees(math.acos(float(np.clip(np.dot(dh, ha) / denom, -1.0, 1.0))))
            if angle >= 150.0:
                counts[species] += 1
    return counts


def validate_system(u, resname: str, pbcatom: int, context: str) -> tuple[object, object, object]:
    solute = u.select_atoms(f"resname {resname}")
    membrane = u.select_atoms(MEMBRANE)
    if len(solute) != 28:
        fail(f"{context}: expected 28 CNF atoms, found {len(solute)}")
    counts = {name: len(membrane.select_atoms(f"resname {name}").residues) for name in LIPID_NAMES}
    if counts != {"POPC": 80, "POPE": 40, "CHL1": 42, "PSM": 14}:
        fail(f"{context}: lipid composition mismatch {counts}")
    if len(membrane.residues) != 176:
        fail(f"{context}: expected 176 lipids")
    if not 1 <= pbcatom <= len(u.atoms) or pbcatom - 1 not in membrane.indices:
        fail(f"{context}: pbcatom {pbcatom} is not in Membrane")
    acceptors = solute.select_atoms("name O1 O2 O3")
    if len(acceptors) != 3:
        fail(f"{context}: expected CNF acceptors O1/O2/O3")
    return solute, membrane, acceptors


def profile_window(root: pathlib.Path, replica: str, resname: str, number: int, stride: int,
                   discard_ps: float, pbcatom: int, output: str) -> tuple[int, int, str]:
    final = pathlib.Path(output)
    temporary = final.with_suffix(".tsv.tmp")
    written = 0
    with temporary.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=PROFILE_FIELDS, delimiter="\t")
        writer.writeheader()
        for segment, xtc in enumerate(resolve_xtcs(root, number), start=1):
            u = mda.Universe(str(resolve_tpr(root, number)), str(xtc))
            solute, membrane, acceptors = validate_system(u, resname, pbcatom, f"R{replica} W{number} S{segment}")
            sh, mh = heavy(solute), heavy(membrane)
            donors = donor_pairs(membrane)
            species_indices = species_resindices(membrane)
            anchor = u.atoms[pbcatom - 1]
            previous_time = None
            for frame_index, ts in enumerate(u.trajectory[::stride]):
                if segment == 1 and ts.time < discard_ps:
                    continue
                if not np.all(np.isfinite(ts.dimensions[:3])) or np.any(ts.dimensions[:3] <= 0):
                    fail(f"R{replica} W{number}: invalid periodic box")
                if previous_time is not None and abs((ts.time - previous_time) - 2.0 * stride) > 0.02:
                    fail(f"R{replica} W{number}: unexpected XTC cadence")
                previous_time = ts.time
                box = ts.dimensions
                minima = minimum_residue_distances(sh, mh, box)
                hbonds = hbond_counts(acceptors, donors, box)
                groups = chemical_contact_counts(sh, mh, box)
                solute_com = pbc_center_of_mass(solute, box, solute.positions[0].copy())
                membrane_com = pbc_center_of_mass(membrane, box, anchor.position.copy())
                dz = solute_com[2] - membrane_com[2]
                dz -= box[2] * np.round(dz / box[2])
                z_nm = abs(dz) / 10.0
                total_contact = 0
                rows = []
                for species in LIPID_NAMES:
                    values = [minima.get(int(idx), math.inf) for idx in species_indices[species]]
                    contact_counts = [sum(value <= cutoff for value in values) for cutoff in CONTACT_CUTOFFS_A]
                    available_counts = [sum(value <= cutoff for value in values) for cutoff in AVAILABILITY_CUTOFFS_A]
                    total_contact += contact_counts[1]
                    row = {
                        "compound": "CNFD", "replica": replica, "window": number, "segment": segment,
                        "frame": frame_index, "time_ps": f"{ts.time:.3f}", "z_nm": f"{z_nm:.5f}",
                        "species": species, "contact_0p40": contact_counts[0], "contact_0p45": contact_counts[1],
                        "contact_0p50": contact_counts[2], "available_1p00": available_counts[0],
                        "available_1p20": available_counts[1], "available_1p50": available_counts[2],
                        "hbond_count": hbonds[species],
                    }
                    for field in PROFILE_FIELDS[15:]:
                        row[field] = groups[species].get(field, 0)
                    rows.append(row)
                # Accounting gate against the grouped metric definition.
                pairs = capped_distance(sh.positions, mh.positions, 4.5, box=box, return_distances=False)
                grouped = len(np.unique(mh.resindices[pairs[:, 1]])) if len(pairs) else 0
                if total_contact != grouped:
                    fail(f"R{replica} W{number}: species contacts {total_contact} != grouped {grouped}")
                for row in rows:
                    writer.writerow(row)
                    written += 1
            u.trajectory.close()
    temporary.replace(final)
    return number, written, str(final)


def persistence_window(root: pathlib.Path, replica: str, resname: str, number: int, stride: int,
                       discard_ps: float, pbcatom: int, output: str) -> tuple[int, int, str]:
    base = pathlib.Path(output)
    episode_tmp = base.with_suffix(".episodes.tmp")
    distance_tmp = base.with_suffix(".distances.tmp")
    episodes_written = 0
    with episode_tmp.open("w", newline="") as eh, distance_tmp.open("w", newline="") as dh:
        ew = csv.DictWriter(eh, fieldnames=EPISODE_FIELDS, delimiter="\t"); ew.writeheader()
        dw = csv.DictWriter(dh, fieldnames=DISTANCE_FIELDS, delimiter="\t"); dw.writeheader()
        for segment, xtc in enumerate(resolve_xtcs(root, number), start=1):
            u = mda.Universe(str(resolve_tpr(root, number)), str(xtc))
            solute, membrane, _ = validate_system(u, resname, pbcatom, f"R{replica} W{number} S{segment}")
            sh, mh = heavy(solute), heavy(membrane)
            species_indices = species_resindices(membrane)
            species_for = {int(idx): species for species, indices in species_indices.items() for idx in indices}
            anchor = u.atoms[pbcatom - 1]
            active: dict[int, float] = {}
            last_time = None
            for frame_index, ts in enumerate(u.trajectory[::stride]):
                if segment == 1 and ts.time < discard_ps:
                    continue
                box = ts.dimensions
                minima = minimum_residue_distances(sh, mh, box)
                solute_com = pbc_center_of_mass(solute, box, solute.positions[0].copy())
                membrane_com = pbc_center_of_mass(membrane, box, anchor.position.copy())
                dz = solute_com[2] - membrane_com[2]; dz -= box[2] * np.round(dz / box[2])
                z_nm = abs(dz) / 10.0
                for species, indices in species_indices.items():
                    finite = [minima.get(int(idx), math.inf) for idx in indices]
                    minimum = min(finite) / 10.0 if finite and math.isfinite(min(finite)) else math.nan
                    dw.writerow({"compound":"CNFD", "replica":replica, "window":number, "segment":segment,
                                 "frame":frame_index, "time_ps":f"{ts.time:.3f}", "z_nm":f"{z_nm:.5f}",
                                 "species":species, "minimum_distance_nm":f"{minimum:.5f}"})
                candidate_indices = set(minima) | set(active)
                for residx in candidate_indices:
                    distance = minima.get(residx, math.inf)
                    if residx not in active and distance <= 4.5:
                        active[residx] = ts.time
                    elif residx in active and distance > 5.0:
                        start = active.pop(residx)
                        ew.writerow({"compound":"CNFD", "replica":replica, "window":number, "segment":segment,
                                     "species":species_for[residx], "lipid_resindex":residx,
                                     "start_ps":f"{start:.3f}", "end_ps":f"{ts.time:.3f}",
                                     "duration_ps":f"{ts.time-start:.3f}"})
                        episodes_written += 1
                last_time = ts.time
            if last_time is not None:
                for residx, start in active.items():
                    ew.writerow({"compound":"CNFD", "replica":replica, "window":number, "segment":segment,
                                 "species":species_for[residx], "lipid_resindex":residx,
                                 "start_ps":f"{start:.3f}", "end_ps":f"{last_time:.3f}",
                                 "duration_ps":f"{last_time-start:.3f}"})
                    episodes_written += 1
            active.clear()
            u.trajectory.close()
    episode_final = base.with_suffix(".episodes.tsv")
    distance_final = base.with_suffix(".distances.tsv")
    episode_tmp.replace(episode_final); distance_tmp.replace(distance_final)
    return number, episodes_written, str(base)


def valid_part(path: pathlib.Path, mode: str) -> bool:
    candidates = [path] if mode == "profile" else [path.with_suffix(".episodes.tsv"), path.with_suffix(".distances.tsv")]
    return all(candidate.is_file() and candidate.stat().st_size > 30 for candidate in candidates)


def concatenate(parts: list[pathlib.Path], target: pathlib.Path, fields: list[str]) -> int:
    target_tmp = target.with_suffix(target.suffix + ".tmp")
    count = 0
    with target_tmp.open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=fields, delimiter="\t"); writer.writeheader()
        for part in parts:
            with part.open(newline="") as source:
                for row in csv.DictReader(source, delimiter="\t"):
                    writer.writerow(row); count += 1
    target_tmp.replace(target)
    return count


def parse_numbers(value: str) -> list[int]:
    numbers = list(range(46)) if value == "all" else [int(item) for item in value.split(",")]
    if not numbers or len(numbers) != len(set(numbers)) or any(n < 0 or n > 45 for n in numbers):
        fail("invalid window selection")
    return numbers


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--tasks", required=True)
    parser.add_argument("--mode", choices=("profile", "persistence"), required=True)
    parser.add_argument("--windows", default="all")
    parser.add_argument("--discard-ps", type=float, default=2000.0)
    parser.add_argument("--stride", type=int, default=25)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--outdir", required=True)
    parser.add_argument("--pbcatom", type=int, default=DEFAULT_PBCATOM)
    parser.add_argument("--preflight", action="store_true")
    args = parser.parse_args()
    if mda is None:
        fail("MDAnalysis is required; install requirements-lipid-specific.txt")
    rows = manifest_rows(pathlib.Path(args.manifest))
    tasks = [int(item) for item in args.tasks.split(",")]
    windows = parse_numbers(args.windows)
    if args.stride < 1 or args.workers < 1:
        fail("stride and workers must be positive")
    selected = []
    for task in tasks:
        if not 0 <= task < len(rows): fail(f"task {task} outside manifest")
        item = rows[task]
        if item["compound"] != "CNFD" or item["resname"] != "CNF":
            fail(f"task {task} is not CNFD/CNF")
        root = pathlib.Path(item["root"])
        for number in windows:
            resolve_tpr(root, number); resolve_xtcs(root, number)
        selected.append((task, item, root))
    print(f"ARCHITECT_PREFLIGHT=PASS tasks={tasks} replicas={[x[1]['replica'] for x in selected]} windows={windows}")
    print(f"ARCHITECT_CONTRACT=CNF28_LIPIDS176_PBC{args.pbcatom}_DISCARD_FIRST_SEGMENT_ONLY")
    if args.preflight:
        return
    outdir = pathlib.Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)
    for task, item, root in selected:
        replica = item["replica"]
        partdir = outdir / f".CNFD_replica{replica}_{args.mode}_parts"; partdir.mkdir(exist_ok=True)
        jobs, completed = [], []
        for number in windows:
            part = partdir / f"window_{number:02d}.tsv"
            if args.resume and valid_part(part, args.mode):
                completed.append((number, 0, str(part)))
                print(f"ARCHITECT_WINDOW=REUSED mode={args.mode} replica={replica} window={number}", flush=True)
            else:
                func = profile_window if args.mode == "profile" else persistence_window
                jobs.append((func, (root, replica, item["resname"], number, args.stride, args.discard_ps,
                                    args.pbcatom, str(part))))
        with ProcessPoolExecutor(max_workers=min(args.workers, max(1, len(jobs)))) as executor:
            futures = [executor.submit(func, *job) for func, job in jobs]
            for future in as_completed(futures):
                result = future.result(); completed.append(result)
                print(f"ARCHITECT_WINDOW=PASS mode={args.mode} replica={replica} window={result[0]} rows={result[1]}", flush=True)
                print(f"ARCHITECT_PROGRESS mode={args.mode} replica={replica} complete={len(completed)}/{len(windows)}", flush=True)
        ordered = [partdir / f"window_{number:02d}.tsv" for number in sorted(windows)]
        if args.mode == "profile":
            count = concatenate(ordered, outdir / f"CNFD_replica{replica}_lipid_profile.tsv", PROFILE_FIELDS)
        else:
            count = concatenate([p.with_suffix(".episodes.tsv") for p in ordered], outdir / f"CNFD_replica{replica}_persistence_episodes.tsv", EPISODE_FIELDS)
            concatenate([p.with_suffix(".distances.tsv") for p in ordered], outdir / f"CNFD_replica{replica}_conditional_distances.tsv", DISTANCE_FIELDS)
        print(f"ARCHITECT_ANALYSIS=PASS mode={args.mode} compound=CNFD replica={replica} rows={count}", flush=True)


if __name__ == "__main__":
    main()
