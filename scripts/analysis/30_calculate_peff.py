#!/usr/bin/env python3
"""Calculate canonical CNFD intrinsic permeability with the ISD model.

The three PMF replicas are independently referenced to their mean bulk value
at z >= 3.5 nm and then averaged.  The PMF is combined with either:

1. ``diffusion_profile.dat``: primary numerical-ACF/Hummer estimator;
2. ``diffusion_profile_pacf.dat``: bi-exponential PACF sensitivity estimator.

Both diffusion profiles derive from the same restrained trajectories and the
same Hummer position-autocorrelation formalism.  Their comparison is therefore
an estimator sensitivity analysis, not independent validation.

The archived coordinate covers one half of a symmetric bilayer.  This script
integrates that half-bilayer resistance and multiplies it by two exactly once
before calculating P_eff = 1 / R_total.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
PMF_DIR = ROOT / "data" / "pmf"
DIFFUSION_DIR = ROOT / "data" / "diffusion"
DEFAULT_OUTPUT = ROOT / "data" / "audit" / "peff_recalculation.tsv"

TEMPERATURE_K = 310.15
R_KJ_MOL_K = 0.008314462
BETA_MOL_KJ = 1.0 / (R_KJ_MOL_K * TEMPERATURE_K)
BULK_Z_MIN_NM = 3.5
NM_TO_CM = 1.0e-7


def read_two_columns(path: Path) -> np.ndarray:
    rows: list[tuple[float, float]] = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "@", "&")):
            continue
        fields = line.split()
        if len(fields) < 2:
            continue
        try:
            rows.append((float(fields[0]), float(fields[1])))
        except ValueError:
            continue
    if len(rows) < 3:
        raise RuntimeError(f"Insufficient numeric data in {path}")
    array = np.asarray(rows, dtype=float)
    array = array[np.argsort(array[:, 0])]
    if np.any(np.diff(array[:, 0]) <= 0):
        raise RuntimeError(f"Coordinate is not strictly increasing in {path}")
    return array


def normalize_pmf(profile: np.ndarray) -> np.ndarray:
    bulk = profile[profile[:, 0] >= BULK_Z_MIN_NM, 1]
    if bulk.size < 3:
        raise RuntimeError("PMF bulk region contains fewer than three points")
    normalized = profile.copy()
    normalized[:, 1] -= float(np.mean(bulk))
    return normalized


def mean_pmf() -> np.ndarray:
    replicas = [normalize_pmf(read_two_columns(PMF_DIR / f"pmf_replica{index}_full.xvg")) for index in (1, 2, 3)]
    lower = max(float(np.min(profile[:, 0])) for profile in replicas)
    upper = min(float(np.max(profile[:, 0])) for profile in replicas)
    reference_z = replicas[0][:, 0]
    reference_z = reference_z[(reference_z >= lower) & (reference_z <= upper)]
    values = [np.interp(reference_z, profile[:, 0], profile[:, 1]) for profile in replicas]
    return np.column_stack((reference_z, np.mean(values, axis=0)))


def integrate_isd(pmf: np.ndarray, diffusion: np.ndarray) -> dict[str, float]:
    z_min = max(float(np.min(pmf[:, 0])), float(np.min(diffusion[:, 0])))
    z_max = min(float(np.max(pmf[:, 0])), float(np.max(diffusion[:, 0])))
    if z_max <= z_min:
        raise RuntimeError("PMF and diffusion profiles do not overlap")

    grid = np.linspace(z_min, z_max, 1001)
    free_energy_kj_mol = np.interp(grid, pmf[:, 0], pmf[:, 1])
    diffusion_cm2_s = np.interp(grid, diffusion[:, 0], diffusion[:, 1]) * 1.0e-5
    if np.any(diffusion_cm2_s <= 0) or not np.all(np.isfinite(diffusion_cm2_s)):
        raise RuntimeError("Diffusion profile is non-positive or non-finite after interpolation")

    integrand = np.exp(BETA_MOL_KJ * free_energy_kj_mol) / diffusion_cm2_s
    half_resistance_s_cm = float(np.trapezoid(integrand, grid * NM_TO_CM))
    full_resistance_s_cm = 2.0 * half_resistance_s_cm
    return {
        "z_min_nm": z_min,
        "z_max_nm": z_max,
        "half_resistance_s_cm": half_resistance_s_cm,
        "full_resistance_s_cm": full_resistance_s_cm,
        "peff_cm_s": 1.0 / full_resistance_s_cm,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    pmf = mean_pmf()
    methods = {
        "numerical_acf_primary": DIFFUSION_DIR / "diffusion_profile.dat",
        "biexponential_pacf_sensitivity": DIFFUSION_DIR / "diffusion_profile_pacf.dat",
    }

    rows = [["method", "z_min_nm", "z_max_nm", "half_resistance_s_cm", "full_resistance_s_cm", "peff_cm_s"]]
    results: dict[str, dict[str, float]] = {}
    for method, path in methods.items():
        results[method] = integrate_isd(pmf, read_two_columns(path))
        value = results[method]
        rows.append([
            method,
            f"{value['z_min_nm']:.8f}",
            f"{value['z_max_nm']:.8f}",
            f"{value['half_resistance_s_cm']:.10e}",
            f"{value['full_resistance_s_cm']:.10e}",
            f"{value['peff_cm_s']:.10e}",
        ])

    expected = {
        "numerical_acf_primary": 9.08574615e-2,
        "biexponential_pacf_sensitivity": 1.13624926e-1,
    }
    for method, target in expected.items():
        observed = results[method]["peff_cm_s"]
        if not np.isclose(observed, target, rtol=2.0e-6, atol=1.0e-10):
            raise RuntimeError(f"Canonical gate failed for {method}: observed={observed:.10e}, expected={target:.10e}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        csv.writer(handle, delimiter="\t", lineterminator="\n").writerows(rows)

    print("ARCHITECT_PEFF_RECALCULATION=PASS")
    print(f"PRIMARY_PEFF_CM_S={results['numerical_acf_primary']['peff_cm_s']:.8e}")
    print(f"PACF_SENSITIVITY_PEFF_CM_S={results['biexponential_pacf_sensitivity']['peff_cm_s']:.8e}")
    print(f"OUTPUT={args.output}")


if __name__ == "__main__":
    main()
