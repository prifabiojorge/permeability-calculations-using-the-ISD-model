#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
workdir="${TMPDIR:-/tmp}/cnfd_grompp_smoke"
rm -rf "$workdir"
mkdir -p "$workdir"

gmx grompp \
  -f "$root/inputs/gromacs/umbrella_prod_0.mdp" \
  -c "$root/inputs/structures/cnfd_system_window23.gro" \
  -p "$root/inputs/topologies/topol.top" \
  -n "$root/inputs/gromacs/index.ndx" \
  -o "$workdir/cnfd_window23.tpr" \
  -maxwarn 0

test -s "$workdir/cnfd_window23.tpr"
printf 'ARCHITECT_GROMPP=PASS\n'
