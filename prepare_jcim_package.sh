#!/bin/bash
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil

# ==============================================================================
# Script: prepare_jcim_package.sh
# Purpose: Pack essential "lightweight" data for JCIM reproducibility 
#          requirements, excluding heavy trajectories (.xtc, .trr).
# Target: Journal of Chemical Information and Modeling (ACS)
# ==============================================================================

# 1. Define package name
PKG_NAME="CNFD_JCIM_Reproducibility_$(date +%Y%m%d).zip"
OUT_DIR="./JCIM_Bundle"

echo "----------------------------------------------------------------"
echo "Starting packaging for JCIM submission..."
echo "Target File: $PKG_NAME"
echo "----------------------------------------------------------------"

# 2. Cleanup old attempts
rm -rf "$OUT_DIR" "$PKG_NAME"
mkdir -p "$OUT_DIR"

# 3. Use find to copy ONLY lightweight files preserving structure
# Including: Topology, MDP, NDX, GRO (final/initial), XVG, DAT, SH, PY, SLURM, LOG
echo "Gathering files (Topology, Parameters, Results, Scripts)..."

find . -maxdepth 10 \
    \( -name "*.top" -o -name "*.itp" -o -name "*.prm" -o \
       -name "*.mdp" -o -name "*.ndx" -o -name "*.gro" -o \
       -name "*.xvg" -o -name "*.dat" -o -name "*.sh" -o \
       -name "*.py" -o -name "*.slurm" -o -name "*.log" -o \
       -name "README*" -o -name "*.csv" -o -name "*.txt" \) \
    -not -path "./$OUT_DIR/*" \
    -not -name "*#*" \
    -not -name ".*" \
    -exec cp --parents \{\} "$OUT_DIR" \;

# 4. Zip the bundled folder
if command -v zip >/dev/null 2>&1; then
    echo "Zipping package..."
    zip -r "$PKG_NAME" "$OUT_DIR"
    echo "Done! Package size: $(du -sh $PKG_NAME)"
else
    echo "zip command not found. Creating a tar.gz instead..."
    tar -czvf "${PKG_NAME%.zip}.tar.gz" "$OUT_DIR"
    echo "Done! Package size: $(du -sh ${PKG_NAME%.zip}.tar.gz)"
fi

# 5. Cleanup temp folder
rm -rf "$OUT_DIR"

echo "----------------------------------------------------------------"
echo "SUCCESS: Send the $PKG_NAME file to Zenodo/GitHub."
echo "Important: Do NOT include trajectories (XTC) as per JCIM policy."
echo "----------------------------------------------------------------"
