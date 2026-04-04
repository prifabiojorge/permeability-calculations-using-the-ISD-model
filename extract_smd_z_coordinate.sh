#!/bin/bash
################################################################################
# extract_smd_z_coordinate.sh
# ============================================================================
# Script to extract solute (CNFD) Z-coordinate vs membrane during SMD
# Optimized for: CNFD-PD76 Pipeline - COARACI HPC Cluster
# Author: CNFD-PD76 Pipeline (2026)
# Date: January 2026
#
# Objective:
#   - Extract Z time series from SMD trajectory (smd.xtc)
#   - Use GROMACS gmx distance with groups defined in index.ndx
#   - Generate smd_z.xvg file for analysis and plotting
#
# Input:
#   - smd.tpr (GROMACS binary file)
#   - smd.xtc (SMD trajectory)
#   - index.ndx (containing "CNFD" and "Membrane" or "Lipid" groups)
#
# Output:
#   - smd_z.xvg (Z-coordinate vs time)
#   - smd_z_all_components.xvg (X, Y, Z for diagnostic purposes)
#
# Usage:
#   bash extract_smd_z_coordinate.sh replica1
#   bash extract_smd_z_coordinate.sh replica1 replica2 replica3
#
################################################################################

set -euo pipefail

# ============================================================================
# CONFIGURATION
# ============================================================================

# Output colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Log functions
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[⚠]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

# ============================================================================
# INITIAL VALIDATIONS
# ============================================================================

# Check if at least one directory was provided
if [ $# -lt 1 ]; then
    print_error "No replica directory provided!"
    echo "Usage: bash extract_smd_z_coordinate.sh replica1 [replica2 replica3 ...]"
    exit 1
fi

# Check if gmx is available
if ! command -v gmx_mpi &> /dev/null; then
    print_error "GROMACS 'gmx' not found in PATH!"
    echo "Ensure GROMACS is installed and sourced (source gmxrc.bash)"
    exit 1
fi

print_info "GROMACS version: $(gmx --version 2>&1 | head -1)"

# ============================================================================
# PROCESSING REPLICAS
# ============================================================================

for REPLICA_DIR in "$@"; do
    
    echo ""
    echo "═══════════════════════════════════════════════════════════════════════════════"
    print_info "Processing replica: $REPLICA_DIR"
    echo "═══════════════════════════════════════════════════════════════════════════════"
    
    # ────────────────────────────────────────────────────────────────────────────────
    # CHECK REQUIRED FILES
    # ────────────────────────────────────────────────────────────────────────────────
    
    TPR_FILE="${REPLICA_DIR}/smd.tpr"
    XTC_FILE="${REPLICA_DIR}/smd.xtc"
    NDX_FILE="${REPLICA_DIR}/index.ndx"
    
    # Verify TPR
    if [ ! -f "$TPR_FILE" ]; then
        print_warning "File $TPR_FILE not found. Searching for alternatives..."
        
        found_tpr=$(find "$REPLICA_DIR" -maxdepth 1 -name "*.tpr" -type f | head -1)
        if [ -n "$found_tpr" ]; then
            TPR_FILE="$found_tpr"
            print_info "Using: $TPR_FILE"
        else
            print_error "No .tpr file found in $REPLICA_DIR"
            continue
        fi
    else
        print_success "TPR found: $TPR_FILE"
    fi
    
    # Verify XTC
    if [ ! -f "$XTC_FILE" ]; then
        print_warning "File $XTC_FILE not found. Searching for alternatives..."
        
        found_xtc=$(find "$REPLICA_DIR" -maxdepth 1 -name "smd*.xtc" -type f | head -1)
        if [ -n "$found_xtc" ]; then
            XTC_FILE="$found_xtc"
            print_info "Using: $XTC_FILE"
        else
            print_error "No .xtc file found in $REPLICA_DIR"
            continue
        fi
    else
        print_success "XTC found: $XTC_FILE"
    fi
    
    # Verify NDX (global or local)
    if [ ! -f "$NDX_FILE" ]; then
        print_warning "index.ndx not found in $REPLICA_DIR"
        
        if [ -f "index.ndx" ]; then
            NDX_FILE="index.ndx"
            print_info "Using global index.ndx: $NDX_FILE"
        else
            print_warning "No index.ndx found. GROMACS will attempt automatic selection."
            NDX_FILE=""
        fi
    else
        print_success "NDX found: $NDX_FILE"
    fi
    
    # ────────────────────────────────────────────────────────────────────────────────
    # EXTRACT Z-COORDINATE WITH GMX DISTANCE
    # ────────────────────────────────────────────────────────────────────────────────
    
    OUTPUT_XYZ="${REPLICA_DIR}/smd_z_all_components.xvg"
    OUTPUT_Z="${REPLICA_DIR}/smd_z.xvg"
    
    print_info "Extracting Z time series (CNFD-Membrane COM distance)..."
    
    # Prepare gmx distance command
    gmx_cmd="gmx_mpi distance -f '$XTC_FILE' -s '$TPR_FILE'"
    
    if [ -n "$NDX_FILE" ]; then
        gmx_cmd="$gmx_cmd -n '$NDX_FILE'"
    fi
    
    gmx_cmd="$gmx_cmd -oxyz '$OUTPUT_XYZ' -xvg none 2>&1"
    
    # Execute extraction
    if eval "$gmx_cmd" > /dev/null 2>&1; then
        print_success "Extraction with gmx distance completed"
    else
        print_warning "gmx distance failed. Retrying with automatic selection..."
        
        # Fallback: create automatic selection
        echo "CNFD" | gmx_trjconv_input="CNFD
Membrane" gmx distance -f "$XTC_FILE" -s "$TPR_FILE" \
            -oxyz "$OUTPUT_XYZ" -xvg none 2>&1 || {
            print_error "Could not extract Z coordinates"
            continue
        }
    fi
    
    # ────────────────────────────────────────────────────────────────────────────────
    # PROCESS FILE TO EXTRACT ONLY Z
    # ────────────────────────────────────────────────────────────────────────────────
    
    if [ ! -f "$OUTPUT_XYZ" ]; then
        print_warning "Output file was not created. Trying alternative approach..."
        
        print_info "Using alternative: gmx distance with direct selection..."
        
        gmx_mpi distance -f "$XTC_FILE" -s "$TPR_FILE" \
            -select 'z' -xvg none > "$OUTPUT_Z" 2>/dev/null || {
            print_error "Alternative approach failed as well"
            continue
        }
    else
        # Extract Z column (column 4 in 1-indexed)
        # Format: time, dX, dY, dZ
        print_info "Processing XYZ file to extract Z component..."
        
        awk 'NR==1 {
            print $1, $4;  # Time, Z component
            next
        }
        !/^[@#]/ && NF>=4 {
            printf "%s %s\n", $1, $4
        }' "$OUTPUT_XYZ" > "$OUTPUT_Z"
    fi
    
    # ────────────────────────────────────────────────────────────────────────────────
    # OUTPUT VALIDATION
    # ────────────────────────────────────────────────────────────────────────────────
    
    if [ ! -f "$OUTPUT_Z" ]; then
        print_error "File $OUTPUT_Z was not created!"
        continue
    fi
    
    # Count data frames (ignoring comments)
    n_frames=$(grep -c -v '^[#@]' "$OUTPUT_Z" || echo "0")
    
    if [ "$n_frames" -lt 2 ]; then
        print_error "File $OUTPUT_Z is empty or corrupted!"
        print_warning "File content snippet:"
        head -20 "$OUTPUT_Z"
        continue
    fi
    
    print_success "Z-coordinate extracted successfully"
    print_success "Total frames: $n_frames"
    
    # ────────────────────────────────────────────────────────────────────────────────
    # QUICK STATISTICS
    # ────────────────────────────────────────────────────────────────────────────────
    
    z_values=$(awk '!/^[@#]/ {print $2}' "$OUTPUT_Z")
    
    if command -v python3 &> /dev/null; then
        python3 << 'PYTHON_STATS'
import sys
import numpy as np

z_data = sys.stdin.read().strip().split('\n')
z_array = np.array([float(z) for z in z_data if z])

if len(z_array) > 0:
    print(f"\n  Min Z:       {np.min(z_array):.3f} nm")
    print(f"  Max Z:       {np.max(z_array):.3f} nm")
    print(f"  Mean Z:      {np.mean(z_array):.3f} nm")
    print(f"  Total ΔZ:    {abs(z_array[-1] - z_array[0]):.3f} nm")
PYTHON_STATS
    fi
    
    print_success "Output file: $OUTPUT_Z"
    echo ""

done

# ============================================================================
# FINAL SUMMARY
# ============================================================================

echo "═══════════════════════════════════════════════════════════════════════════════"
print_success "Z-coordinate extraction process completed!"
echo "═══════════════════════════════════════════════════════════════════════════════"
echo ""
echo "Next steps:"
echo "  1. Generate Figure S1 (Z trajectory):"
echo "     python plot_smd_trajectory.py -d replica1 replica2 replica3"
echo ""
echo "  2. Generate Figure S2 (Pulling force):"
echo "     python plot_smd_force.py -d replica1 replica2 replica3 --smooth"
echo ""

exit 0
