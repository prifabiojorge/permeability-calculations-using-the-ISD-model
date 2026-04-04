#!/usr/bin/env python3
"""
MOL2 FINAL para CGenFF - VERSÃO CORRIGIDA
=========================================
Usa C.ar para TODOS os carbonos da naftoquinona (estrutura aromática)
Sem depender de RDKit
"""

import numpy as np

# Cargas CHELPG
CHELPG_CHARGES = {
    0: -0.010212,   1: -0.107124,   2: 0.250123,    3: -0.290185,
    4: 0.459307,    5: 0.403116,    6: -0.318975,   7: 0.305433,
    8: 0.015561,    9: -0.272775,   10: -0.124140,  11: -0.070130,
    12: -0.027953,  13: -0.163625,  14: -0.103594,  15: -0.069632,
    16: -0.461475,  17: -0.533469,  18: 0.049523,   19: 0.070063,
    20: 0.159265,   21: 0.134884,   22: 0.090409,   23: 0.062058,
    24: 0.124024,   25: 0.156610,   26: 0.149073,   27: 0.123837
}

def read_xyz(filename='CNFD_opt.xyz'):
    """Lê XYZ"""
    atoms = []
    coords = []
    with open(filename, 'r') as f:
        natoms = int(f.readline().strip())
        f.readline()
        for i in range(natoms):
            parts = f.readline().split()
            atoms.append(parts[0])
            coords.append([float(x) for x in parts[1:4]])
    return atoms, np.array(coords)

def infer_bonds(atoms, coords):
    """Inferir ligações por distância vdW"""
    bonds = []
    natoms = len(atoms)
    
    # Cutoffs conservadores
    cc_cutoff = 1.60  # C-C
    co_cutoff = 1.50  # C-O
    ch_cutoff = 1.15  # C-H
    
    for i in range(natoms):
        for j in range(i+1, natoms):
            atom_i, atom_j = atoms[i], atoms[j]
            dist = np.linalg.norm(coords[i] - coords[j])
            
            # Determinar cutoff
            if atom_i == 'C' and atom_j == 'C':
                cutoff = cc_cutoff
            elif (atom_i == 'C' and atom_j == 'O') or (atom_i == 'O' and atom_j == 'C'):
                cutoff = co_cutoff
            elif (atom_i == 'C' and atom_j == 'H') or (atom_i == 'H' and atom_j == 'C'):
                cutoff = ch_cutoff
            elif (atom_i == 'O' and atom_j == 'H') or (atom_i == 'H' and atom_j == 'O'):
                cutoff = 1.05
            else:
                continue
            
            if dist < cutoff:
                bonds.append((i+1, j+1, 1))
    
    return bonds

def write_mol2_final(atoms, coords, charges, filename='CNFD.mol2'):
    """
    Escreve MOL2 com tipos Sybyl CORRETOS
    - C.ar para TODOS os carbonos (naftoquinona é aromática!)
    - O.2 para oxigênios
    - H para hidrogênios
    """
    
    bonds = infer_bonds(atoms, coords)
    
    # Renomear átomos
    atom_counts = {}
    atom_names = []
    for atom in atoms:
        count = atom_counts.get(atom, 0) + 1
        atom_counts[atom] = count
        atom_names.append(f"{atom}{count}")
    
    with open(filename, 'w') as f:
        # MOLECULE
        f.write("@<TRIPOS>MOLECULE\n")
        f.write("CNFD\n")
        f.write(f"{len(atoms)} {len(bonds)} 0 0 0\n")
        f.write("SMALL\nNO_CHARGES\n\n")
        f.write("CNFD naphthalene (AROMATIC) with CHELPG charges\n")
        f.write("CGenFF compatible\n\n")
        
        # ATOM - TIPOS CORRETOS!
        f.write("@<TRIPOS>ATOM\n")
        for i, atom in enumerate(atoms):
            charge = charges.get(i, 0.0)
            
            # TIPOS SYBYL CORRETOS:
            if atom == 'C':
                sybyl = 'C.ar'  # AROMÁTICO (naphthalene é aromático)
            elif atom == 'O':
                sybyl = 'O.2'   # Oxigênio sp2
            elif atom == 'H':
                sybyl = 'H'     # Hidrogênio
            else:
                sybyl = 'X'
            
            f.write(
                f"{i+1:>7} {atom_names[i]:<5} "
                f"{coords[i,0]:>10.4f} {coords[i,1]:>10.4f} {coords[i,2]:>10.4f} "
                f"{sybyl:<5} 1 CNFD {charge:>10.6f}\n"
            )
        
        # BOND
        f.write("@<TRIPOS>BOND\n")
        for idx, (i, j, bond_type) in enumerate(bonds):
            f.write(f"{idx+1:>6} {i:>5} {j:>5} {bond_type:>2}\n")
    
    print(f"✅ MOL2 FINAL gerado: {filename}")
    print(f"   Estrutura: Naftoquinona AROMÁTICA")
    print(f"   Tipos Sybyl: C.ar (aromático), O.2, H")
    print(f"   Átomos: {len(atoms)}")
    print(f"   Ligações: {len(bonds)}")

# MAIN
atoms, coords = read_xyz('CNFD_opt.xyz')
write_mol2_final(atoms, coords, CHELPG_CHARGES, 'CNFD.mol2')

print("\n" + "="*60)
print("📤 UPLOAD IMEDIATO:")
print("   https://cgenff.umaryland.edu/")
print("   File: CNFD.mol2")
print("="*60)
