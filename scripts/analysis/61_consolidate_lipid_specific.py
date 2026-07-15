#!/usr/bin/env python3
"""Consolidate CNFD lipid-specific profiles, apply gates, and create compact outputs."""
from __future__ import annotations

import argparse
import csv
import pathlib
from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


SPECIES = ["POPC", "POPE", "CHL1", "PSM"]
CONTACTS = {"0p40": "contact_0p40", "0p45": "contact_0p45", "0p50": "contact_0p50"}
AVAILABLE = {"1p00": "available_1p00", "1p20": "available_1p20", "1p50": "available_1p50"}
GROUP_COLUMNS = [
    "cnf_ether__lipid_polar", "cnf_carbonyl__lipid_polar", "cnf_scaffold__lipid_carbon",
    "cnf_oxygen__cholesterol_oh", "cnf_oxygen__psm_amide_oh", "cnf_oxygen__pope_amino",
]


def sem(series):
    return series.std(ddof=1) / np.sqrt(series.count()) if series.count() > 1 else np.nan


def enrichment_table(frame: pd.DataFrame, contact_col: str, available_col: str) -> pd.DataFrame:
    grouped = frame.groupby(["replica", "window", "species"], as_index=False).agg(
        contact_events=(contact_col, "sum"), available_events=(available_col, "sum"),
        frames=("frame", "size"), contact_frames=(contact_col, lambda x: int((x > 0).sum())),
        z_nm=("z_nm", "mean"), hbond_events=("hbond_count", "sum"),
    )
    totals = grouped.groupby(["replica", "window"])[["contact_events", "available_events"]].transform("sum")
    grouped["contact_fraction"] = grouped.contact_events / totals.contact_events.replace(0, np.nan)
    grouped["available_fraction"] = grouped.available_events / totals.available_events.replace(0, np.nan)
    grouped["enrichment"] = grouped.contact_fraction / grouped.available_fraction.replace(0, np.nan)
    grouped["contact_frame_fraction"] = grouped.contact_frames / grouped.frames
    grouped["estimable"] = grouped.contact_frame_fraction >= 0.20
    grouped.loc[~grouped.estimable, "enrichment"] = np.nan
    return grouped


def consecutive_windows(values: set[int], minimum: int = 3) -> bool:
    ordered = sorted(values)
    run = 1
    for left, right in zip(ordered, ordered[1:]):
        run = run + 1 if right == left + 1 else 1
        if run >= minimum:
            return True
    return False


def write_tsv(frame: pd.DataFrame, path: pathlib.Path) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    frame.to_csv(tmp, sep="\t", index=False, float_format="%.6g")
    tmp.replace(path)


def markdown_table(frame: pd.DataFrame) -> str:
    columns = list(frame.columns)
    lines = ["| " + " | ".join(columns) + " |", "| " + " | ".join(["---"] * len(columns)) + " |"]
    for _, row in frame.iterrows():
        values = []
        for column in columns:
            value = row[column]
            if isinstance(value, (float, np.floating)):
                values.append(f"{value:.5g}" if np.isfinite(value) else "NA")
            else:
                values.append(str(value))
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile-dir", required=True)
    parser.add_argument("--persistence-dir", required=True)
    parser.add_argument("--outdir", required=True)
    args = parser.parse_args()
    profile_dir, persistence_dir, outdir = map(pathlib.Path, (args.profile_dir, args.persistence_dir, args.outdir))
    outdir.mkdir(parents=True, exist_ok=True); figures = outdir / "figures"; figures.mkdir(exist_ok=True)
    profile_files = [profile_dir / f"CNFD_replica{r}_lipid_profile.tsv" for r in (1,2,3)]
    if not all(p.is_file() for p in profile_files): raise SystemExit("ARCHITECT_GATE=FAIL missing profile inputs")
    data = pd.concat([pd.read_csv(p, sep="\t") for p in profile_files], ignore_index=True)
    if set(data.replica.unique()) != {1,2,3} or data.window.nunique() != 46 or set(data.species.unique()) != set(SPECIES):
        raise SystemExit("ARCHITECT_GATE=FAIL profile coverage")
    primary = enrichment_table(data, "contact_0p45", "available_1p20")
    write_tsv(primary, outdir / "cnfd_lipid_enrichment_replica_window.tsv")
    summary = primary.groupby(["window", "species"], as_index=False).agg(
        z_nm=("z_nm", "mean"), enrichment_mean=("enrichment", "mean"), enrichment_sd=("enrichment", "std"),
        enrichment_sem=("enrichment", sem), contact_events_mean=("contact_events", "mean"),
        contact_frame_fraction_mean=("contact_frame_fraction", "mean"), estimable_replicas=("estimable", "sum"),
        hbond_events_mean=("hbond_events", "mean"),
    )
    write_tsv(summary, outdir / "cnfd_lipid_enrichment_summary.tsv")

    sensitivity_frames = []
    for clabel, ccol in CONTACTS.items():
        for alabel, acol in AVAILABLE.items():
            table = enrichment_table(data, ccol, acol)
            table["contact_cutoff_nm"] = float("0." + clabel[-2:])
            table["availability_cutoff_nm"] = float(alabel[0] + "." + alabel[-2:])
            sensitivity_frames.append(table)
    sensitivity = pd.concat(sensitivity_frames, ignore_index=True)
    write_tsv(sensitivity, outdir / "cnfd_lipid_specific_sensitivity.tsv")

    hbond = data.groupby(["replica", "window", "species"], as_index=False).agg(
        frames=("frame", "size"), hbond_events=("hbond_count", "sum"),
        hbond_occupancy=("hbond_count", lambda x: (x > 0).mean()), z_nm=("z_nm", "mean"),
    )
    hbond_summary = hbond.groupby(["window", "species"], as_index=False).agg(
        z_nm=("z_nm", "mean"), hbond_events_mean=("hbond_events", "mean"),
        hbond_occupancy_mean=("hbond_occupancy", "mean"), hbond_occupancy_sd=("hbond_occupancy", "std"),
    )
    write_tsv(hbond_summary, outdir / "cnfd_lipid_hbond_summary.tsv")

    group_matrix = data.groupby(["replica", "window", "species"], as_index=False)[GROUP_COLUMNS].sum()
    group_summary = group_matrix.groupby(["window", "species"], as_index=False)[GROUP_COLUMNS].mean()
    write_tsv(group_summary, outdir / "cnfd_atom_group_contact_matrix.tsv")

    episode_files = [persistence_dir / f"CNFD_replica{r}_persistence_episodes.tsv" for r in (1,2,3)]
    distance_files = [persistence_dir / f"CNFD_replica{r}_conditional_distances.tsv" for r in (1,2,3)]
    if not all(p.is_file() for p in episode_files + distance_files): raise SystemExit("ARCHITECT_GATE=FAIL missing persistence inputs")
    episodes = pd.concat([pd.read_csv(p, sep="\t") for p in episode_files], ignore_index=True)
    # Episodes still active at a 10 ns segment boundary are right-censored.
    episodes["censored"] = episodes.end_ps >= 9998.0
    episodes["uncensored_duration_ps"] = episodes.duration_ps.where(~episodes.censored)
    persistence = episodes.groupby(["replica", "window", "species"], as_index=False).agg(
        episodes=("duration_ps", "size"), duration_median_ps=("uncensored_duration_ps", "median"),
        uncensored_episodes=("uncensored_duration_ps", "count"),
        duration_p90_ps=("uncensored_duration_ps", lambda x: x.quantile(.9)),
        duration_mean_ps=("uncensored_duration_ps", "mean"),
        censored_fraction=("censored", "mean"),
    )
    persistence_summary = persistence.groupby(["window", "species"], as_index=False).agg(
        episodes_mean=("episodes", "mean"), duration_median_ps=("duration_median_ps", "mean"),
        duration_p90_ps=("duration_p90_ps", "mean"), duration_between_replica_sd_ps=("duration_median_ps", "std"),
    )
    write_tsv(persistence_summary, outdir / "cnfd_contact_persistence_anchor_windows.tsv")

    survival_rows = []
    for species, group in episodes.groupby("species"):
        table = group[["duration_ps", "censored"]].sort_values("duration_ps")
        survival = 1.0
        survival_rows.append({"species":species, "time_ps":0.0, "survival":1.0, "at_risk":len(table), "events":0, "censored":0})
        for time in sorted(table.duration_ps.unique()):
            at_risk = int((table.duration_ps >= time).sum())
            same = table[table.duration_ps == time]
            events = int((~same.censored).sum()); censored = int(same.censored.sum())
            if at_risk and events:
                survival *= 1.0 - events / at_risk
            survival_rows.append({"species":species, "time_ps":time, "survival":survival,
                                  "at_risk":at_risk, "events":events, "censored":censored})
    survival_frame = pd.DataFrame(survival_rows)
    write_tsv(survival_frame, outdir / "cnfd_contact_survival.tsv")

    distances = pd.concat([pd.read_csv(p, sep="\t") for p in distance_files], ignore_index=True)
    bins = np.arange(0, 1.505, 0.05)
    hist_rows = []
    for (window, species), group in distances.groupby(["window", "species"]):
        values = group.minimum_distance_nm.dropna().to_numpy()
        if len(values):
            counts, edges = np.histogram(values, bins=bins, density=True)
        else:
            edges = bins
            counts = np.zeros(len(edges) - 1)
        for left, right, density in zip(edges[:-1], edges[1:], counts):
            hist_rows.append({"window":window, "species":species, "r_left_nm":left, "r_right_nm":right, "density":density})
    write_tsv(pd.DataFrame(hist_rows), outdir / "cnfd_conditional_minimum_distance_distributions.tsv")

    # Gate evaluation is deliberately strict and reports candidates rather than forcing a positive result.
    gate_rows = []
    for species in SPECIES:
        species_primary = primary[primary.species == species]
        candidate_windows = set()
        for window, group in species_primary.groupby("window"):
            if len(group) == 3 and group.enrichment.notna().all() and (group.enrichment > 1).all() \
                    and group.enrichment.mean() >= 1.25 and (group.contact_events >= 30).all():
                candidate_windows.add(int(window))
        robust_runs = consecutive_windows(candidate_windows)
        direction_stable = True
        for window in candidate_windows:
            subset = sensitivity[(sensitivity.species == species) & (sensitivity.window == window)]
            if subset.empty or (subset.enrichment.dropna() <= 1).any(): direction_stable = False
        hb_orthogonal = hbond_summary[(hbond_summary.species == species) & (hbond_summary.window.isin(candidate_windows))].hbond_occupancy_mean.max() if candidate_windows else 0.0
        ps = persistence_summary[persistence_summary.species == species]
        own = ps.duration_median_ps.median() if not ps.empty else np.nan
        others = persistence_summary[persistence_summary.species != species].duration_median_ps.median()
        persistence_orthogonal = bool(candidate_windows and np.isfinite(own) and np.isfinite(others) and own > others)
        chemical_columns = {"POPE":"cnf_oxygen__pope_amino", "CHL1":"cnf_oxygen__cholesterol_oh", "PSM":"cnf_oxygen__psm_amide_oh"}
        chemical = False
        if species in chemical_columns and candidate_windows:
            subset = data[(data.species == species) & (data.window.isin(candidate_windows))]
            chemical = bool((subset[chemical_columns[species]] > 0).mean() >= 0.01)
        orthogonal = bool(candidate_windows and (hb_orthogonal > 0.01 or persistence_orthogonal or chemical))
        passed = bool(robust_runs and direction_stable and orthogonal)
        gate_rows.append({"species":species, "candidate_windows":",".join(map(str,sorted(candidate_windows))),
                          "three_consecutive_windows":robust_runs, "cutoff_direction_stable":direction_stable,
                          "hbond_occupancy_max":hb_orthogonal, "persistence_superior":persistence_orthogonal,
                          "localized_chemical_contact":bool(chemical), "orthogonal_evidence":orthogonal,
                          "specific_association_gate":passed})
    gates = pd.DataFrame(gate_rows)
    write_tsv(gates, outdir / "cnfd_lipid_specific_gate.tsv")

    colors = {"POPC":"#1f77b4", "POPE":"#2ca02c", "CHL1":"#d97706", "PSM":"#b83280"}
    fig, axes = plt.subplots(3, 1, figsize=(8.0, 9.0), sharex=True)
    for species in SPECIES:
        s = summary[summary.species == species].sort_values("z_nm")
        axes[0].plot(s.z_nm, s.enrichment_mean, label=species, color=colors[species]); axes[0].fill_between(s.z_nm, s.enrichment_mean-s.enrichment_sem, s.enrichment_mean+s.enrichment_sem, color=colors[species], alpha=.15)
        axes[1].plot(s.z_nm, s.contact_frame_fraction_mean, color=colors[species])
        p = persistence_summary[persistence_summary.species == species].sort_values("window")
        zmap = summary[summary.species == species].set_index("window").z_nm
        axes[2].plot([zmap.get(w,np.nan) for w in p.window], p.duration_median_ps, "o-", color=colors[species])
    axes[0].axhline(1, color="black", lw=.8, ls="--"); axes[0].set_ylabel("Local enrichment")
    axes[1].set_ylabel("Contact occupancy"); axes[2].set_ylabel("Median persistence (ps)"); axes[2].set_xlabel("Distance from bilayer center (nm)")
    axes[0].legend(ncol=4, frameon=False); fig.tight_layout(); fig.savefig(figures / "CNFD_lipid_enrichment_occupancy_persistence.png", dpi=300); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    for species in SPECIES:
        curve = survival_frame[survival_frame.species == species]
        ax.step(curve.time_ps, curve.survival, where="post", label=species, color=colors[species])
    ax.set_xlim(0, min(100, survival_frame.time_ps.quantile(.995))); ax.set_ylim(0, 1.02)
    ax.set_xlabel("Contact duration (ps)"); ax.set_ylabel("Survival probability")
    ax.legend(frameon=False); fig.tight_layout(); fig.savefig(figures / "CNFD_lipid_contact_survival.png", dpi=300); plt.close(fig)

    heat = data.groupby("species")[GROUP_COLUMNS].sum().div(data.groupby("species").size(), axis=0) * 1000.0
    heat = np.log10(1.0 + heat)
    fig, ax = plt.subplots(figsize=(9,3.5)); image=ax.imshow(heat.values, aspect="auto", cmap="viridis")
    ax.set_yticks(range(len(heat.index)), heat.index); ax.set_xticks(range(len(heat.columns)), [c.replace("cnf_","").replace("__"," / ").replace("_"," ") for c in heat.columns], rotation=35, ha="right")
    fig.colorbar(image, ax=ax, label="log10(1 + events per 1000 frames)"); fig.tight_layout(); fig.savefig(figures / "CNFD_atom_group_contact_heatmap.png", dpi=300); plt.close(fig)

    passed = gates[gates.specific_association_gate]
    report = ["# CNFD lipid-specific interaction gate", "", "Primary definition: residue contact <= 0.45 nm; local availability <= 1.20 nm.", ""]
    if passed.empty:
        report.append("**ARCHITECT_SPECIFIC_ASSOCIATION=NOT_DEMONSTRATED**")
        report.append("No lipid species met the full enrichment, replication, cutoff-robustness, event-count, continuity, and orthogonal-evidence gate.")
    else:
        report.append("**ARCHITECT_SPECIFIC_ASSOCIATION=PASS**")
        report.append("Passing species: " + ", ".join(passed.species))
    report.extend(["", "Energy rerun is permitted only for passing species.", "", markdown_table(gates)])
    (outdir / "cnfd_lipid_specific_gate_report.md").write_text("\n".join(report)+"\n", encoding="utf-8")
    print(f"ARCHITECT_CONSOLIDATION=PASS profile_rows={len(data)} episodes={len(episodes)}")
    print(f"ARCHITECT_SPECIFIC_ASSOCIATION={'PASS' if not passed.empty else 'NOT_DEMONSTRATED'} species={','.join(passed.species)}")
    print(f"ARCHITECT_FIGURES=PASS directory={figures}")


if __name__ == "__main__":
    main()
