#!/usr/bin/env python3
"""Recalculate reviewer-facing CNFD metrics from the archived profiles.

Definitions are explicit so the manuscript, Supporting Information, and
repository use the same quantities:

* each PMF replica is shifted by its own mean at z >= 3.5 nm;
* inter-replica RMSD is the mean and sample SD of the three pairwise RMSDs;
* diffusion heterogeneity is D_max / D_min over the archived profile;
* the operational core is the common integration interval with z <= 0.5 nm;
* core resistance fractions use the ISD integrand exp(F/RT) / D.

The numerical-ACF profile is primary.  The bi-exponential PACF profile is a
within-formalism sensitivity analysis, not an independent method.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
PMF_DIR = ROOT / "data" / "pmf"
DIFFUSION_DIR = ROOT / "data" / "diffusion"
DEFAULT_OUTPUT = ROOT / "data" / "audit" / "reviewer_metric_audit.tsv"

TEMPERATURE_K = 310.15
R_KJ_MOL_K = 0.008314462618
BETA_MOL_KJ = 1.0 / (R_KJ_MOL_K * TEMPERATURE_K)
BULK_Z_MIN_NM = 3.5
CORE_Z_MAX_NM = 0.5
NM_TO_CM = 1.0e-7


@dataclass(frozen=True)
class Profile:
    z: np.ndarray
    value: np.ndarray


def read_profile(path: Path, min_columns: int = 2) -> Profile:
    rows: list[tuple[float, float]] = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "@", "&")):
            continue
        fields = line.split()
        if len(fields) < min_columns:
            continue
        try:
            rows.append((float(fields[0]), float(fields[1])))
        except ValueError:
            continue
    if len(rows) < 3:
        raise RuntimeError(f"Insufficient numeric data in {path}")
    array = np.asarray(rows, dtype=float)
    order = np.argsort(array[:, 0])
    array = array[order]
    if np.any(np.diff(array[:, 0]) <= 0):
        raise RuntimeError(f"Coordinate is not strictly increasing in {path}")
    return Profile(array[:, 0], array[:, 1])


def normalize_pmf(profile: Profile) -> Profile:
    mask = profile.z >= BULK_Z_MIN_NM
    if int(mask.sum()) < 3:
        raise RuntimeError("PMF bulk reference contains fewer than three points")
    return Profile(profile.z, profile.value - float(np.mean(profile.value[mask])))


def common_grid(profiles: list[Profile], points: int = 20_001) -> np.ndarray:
    lower = max(float(np.min(profile.z)) for profile in profiles)
    upper = min(float(np.max(profile.z)) for profile in profiles)
    if upper <= lower:
        raise RuntimeError("Profiles have no common coordinate interval")
    return np.linspace(lower, upper, points)


def pairwise_rmsd(profiles: list[Profile], upper_z: float | None = None) -> tuple[list[float], float, float]:
    grid = common_grid(profiles)
    if upper_z is not None:
        grid = grid[grid <= upper_z]
    if grid.size < 3:
        raise RuntimeError("RMSD interval contains fewer than three grid points")
    interpolated = [np.interp(grid, profile.z, profile.value) for profile in profiles]
    values = [float(np.sqrt(np.mean((left - right) ** 2))) for left, right in combinations(interpolated, 2)]
    return values, float(np.mean(values)), float(np.std(values, ddof=1))


def diffusion_metrics(profile: Profile) -> dict[str, float]:
    values_cm2_s = profile.value * 1.0e-5
    if np.any(values_cm2_s <= 0) or not np.all(np.isfinite(values_cm2_s)):
        raise RuntimeError("Diffusion profile contains non-positive or non-finite values")
    minimum_index = int(np.argmin(values_cm2_s))
    maximum_index = int(np.argmax(values_cm2_s))
    bulk_mask = profile.z >= BULK_Z_MIN_NM
    return {
        "d_min_cm2_s": float(values_cm2_s[minimum_index]),
        "d_min_z_nm": float(profile.z[minimum_index]),
        "d_max_cm2_s": float(values_cm2_s[maximum_index]),
        "d_max_z_nm": float(profile.z[maximum_index]),
        "d_max_over_d_min": float(values_cm2_s[maximum_index] / values_cm2_s[minimum_index]),
        "d_bulk_mean_cm2_s": float(np.mean(values_cm2_s[bulk_mask])),
        "d_bulk_mean_over_d_min": float(np.mean(values_cm2_s[bulk_mask]) / values_cm2_s[minimum_index]),
    }


def integrate_interval(z: np.ndarray, values: np.ndarray, lower: float, upper: float) -> float:
    if upper <= lower:
        return 0.0
    inside = (z > lower) & (z < upper)
    interval_z = np.concatenate(([lower], z[inside], [upper]))
    interval_values = np.interp(interval_z, z, values)
    return float(np.trapezoid(interval_values, interval_z * NM_TO_CM))


def resistance_metrics(pmf: Profile, diffusion: Profile) -> dict[str, float]:
    grid = common_grid([pmf, diffusion], points=100_001)
    free_energy = np.interp(grid, pmf.z, pmf.value)
    d_cm2_s = np.interp(grid, diffusion.z, diffusion.value) * 1.0e-5
    if np.any(d_cm2_s <= 0):
        raise RuntimeError("Interpolated diffusion profile is non-positive")
    integrand = np.exp(BETA_MOL_KJ * free_energy) / d_cm2_s
    z_lower = float(grid[0])
    z_upper = float(grid[-1])
    core_upper = min(CORE_Z_MAX_NM, z_upper)
    total_half = integrate_interval(grid, integrand, z_lower, z_upper)
    core_half = integrate_interval(grid, integrand, z_lower, core_upper)
    return {
        "integration_z_min_nm": z_lower,
        "integration_z_max_nm": z_upper,
        "core_z_min_nm": z_lower,
        "core_z_max_nm": core_upper,
        "core_coordinate_fraction_pct": 100.0 * (core_upper - z_lower) / (z_upper - z_lower),
        "half_resistance_s_cm": total_half,
        "full_resistance_s_cm": 2.0 * total_half,
        "peff_cm_s": 1.0 / (2.0 * total_half),
        "core_resistance_fraction_pct": 100.0 * core_half / total_half,
    }


def append_metrics(rows: list[list[str]], section: str, method: str, metrics: dict[str, float]) -> None:
    for metric, value in metrics.items():
        rows.append([section, method, metric, f"{value:.10g}"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    pmfs = [normalize_pmf(read_profile(PMF_DIR / f"pmf_replica{replica}_full.xvg")) for replica in (1, 2, 3)]
    primary_diffusion = read_profile(DIFFUSION_DIR / "diffusion_profile.dat", min_columns=3)
    pacf_diffusion = read_profile(DIFFUSION_DIR / "diffusion_profile_pacf.dat", min_columns=3)

    rows: list[list[str]] = [["section", "method_or_scope", "metric", "value"]]

    full_pairs, full_mean, full_sd = pairwise_rmsd(pmfs)
    nonbulk_pairs, nonbulk_mean, nonbulk_sd = pairwise_rmsd(pmfs, upper_z=BULK_Z_MIN_NM)
    for index, value in enumerate(full_pairs, start=1):
        rows.append(["pmf_convergence", "bulk_normalized_full_profile", f"pairwise_rmsd_{index}_kj_mol", f"{value:.10g}"])
    rows.extend([
        ["pmf_convergence", "bulk_normalized_full_profile", "pairwise_rmsd_mean_kj_mol", f"{full_mean:.10g}"],
        ["pmf_convergence", "bulk_normalized_full_profile", "pairwise_rmsd_sample_sd_kj_mol", f"{full_sd:.10g}"],
        ["pmf_convergence", "bulk_normalized_z_le_3p5_nm", "pairwise_rmsd_mean_kj_mol", f"{nonbulk_mean:.10g}"],
        ["pmf_convergence", "bulk_normalized_z_le_3p5_nm", "pairwise_rmsd_sample_sd_kj_mol", f"{nonbulk_sd:.10g}"],
    ])
    for index, value in enumerate(nonbulk_pairs, start=1):
        rows.append(["pmf_convergence", "bulk_normalized_z_le_3p5_nm", f"pairwise_rmsd_{index}_kj_mol", f"{value:.10g}"])

    append_metrics(rows, "diffusion", "numerical_acf_primary", diffusion_metrics(primary_diffusion))
    append_metrics(rows, "diffusion", "biexponential_pacf_sensitivity", diffusion_metrics(pacf_diffusion))

    pmf_grid = common_grid(pmfs)
    mean_pmf = Profile(pmf_grid, np.mean([np.interp(pmf_grid, pmf.z, pmf.value) for pmf in pmfs], axis=0))
    append_metrics(rows, "isd_resistance", "numerical_acf_primary_combined_pmf", resistance_metrics(mean_pmf, primary_diffusion))
    append_metrics(rows, "isd_resistance", "biexponential_pacf_sensitivity_combined_pmf", resistance_metrics(mean_pmf, pacf_diffusion))

    replica_core_fractions: list[float] = []
    for replica, pmf in enumerate(pmfs, start=1):
        metrics = resistance_metrics(pmf, primary_diffusion)
        replica_core_fractions.append(metrics["core_resistance_fraction_pct"])
        rows.append(["isd_resistance", "numerical_acf_primary_by_pmf_replica", f"replica_{replica}_core_fraction_pct", f"{replica_core_fractions[-1]:.10g}"])
    rows.extend([
        ["isd_resistance", "numerical_acf_primary_by_pmf_replica", "core_fraction_mean_pct", f"{np.mean(replica_core_fractions):.10g}"],
        ["isd_resistance", "numerical_acf_primary_by_pmf_replica", "core_fraction_sample_sd_pct", f"{np.std(replica_core_fractions, ddof=1):.10g}"],
    ])

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        csv.writer(handle, delimiter="\t", lineterminator="\n").writerows(rows)

    print(f"ARCHITECT_REVIEWER_METRICS=PASS output={args.output}")
    print(f"RMSD_FULL_KJ_MOL={full_mean:.4f}+/-{full_sd:.4f}")
    print(f"RMSD_NONBULK_KJ_MOL={nonbulk_mean:.4f}+/-{nonbulk_sd:.4f}")
    print(f"CORE_FRACTION_REPLICA_MEAN_PCT={np.mean(replica_core_fractions):.3f}+/-{np.std(replica_core_fractions, ddof=1):.3f}")


if __name__ == "__main__":
    main()
