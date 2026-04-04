#!/usr/bin/env python3
"""
Generate SDF file for CNFD from GRO coordinates.
"""
import numpy as np
import sys

def read_gro_cnf_atoms(gro_file):
    """Extract CNF atoms from GRO file."""
    atoms = []
    with open(gro_file, 'r') as f:
        lines = f.readlines()
    
    # Skip first two lines (title and atom count)
    for i, line in enumerate(lines[2:]):
        line = line.rstrip('\n')
        if not line.strip():
            continue
        # Check if this line contains CNF atom
        if 'CNF' in line[:10]:
            # Parse GRO format: resname (5 chars), atomname (5 chars), atomnumber (5 digits), x, y, z
            # Example: "    1CNF     C1    1   6.411   6.499   3.090"
            # Some lines might have different spacing
            parts = line.split()
            if len(parts) >= 6:
                # Try to parse
                atom_name = parts[1]
                atom_num = int(parts[2])
                x = float(parts[3])
                y = float(parts[4])
                z = float(parts[5])
                
                # Determine element from atom name
                if atom_name.startswith('C'):
                    element = 'C'
                elif atom_name.startswith('O'):
                    element = 'O'
                elif atom_name.startswith('H'):
                    element = 'H'
                elif atom_name.startswith('CL') or atom_name.startswith('Cl'):
                    element = 'Cl'
                else:
                    element = atom_name[0]  # fallback
                
                atoms.append({
                    'id': atom_num,
                    'name': atom_name,
                    'element': element,
                    'x': x,
                    'y': y,
                    'z': z
                })
    
    return atoms

def guess_bonds(atoms, max_bond_length=0.16):  # 0.16 nm = 1.6 Å
    """Guess bonds based on distances."""
    bonds = []
    n = len(atoms)
    positions = np.array([(a['x'], a['y'], a['z']) for a in atoms])
    
    for i in range(n):
        for j in range(i+1, n):
            dist = np.linalg.norm(positions[i] - positions[j])
            if dist < max_bond_length:
                # Determine bond order (single=1)
                # For simplicity, assign single bonds
                bond_type = 1
                bonds.append((i+1, j+1, bond_type))  # 1-indexed for SDF
    
    return bonds

def write_sdf(atoms, bonds, output_file):
    """Write SDF file."""
    with open(output_file, 'w') as f:
        # Header
        f.write('CNFD\n')
        f.write('  Generated from GRO coordinates\n')
        f.write('\n')
        
        # Counts line
        f.write(f'{len(atoms):3d}{len(bonds):3d}  0  0  0  0  0  0  0  0  1 V2000\n')
        
        # Atom block
        for atom in atoms:
            x, y, z = atom['x'], atom['y'], atom['z']
            element = atom['element']
            # Convert nm to Ångström
            x_ang = x * 10.0
            y_ang = y * 10.0
            z_ang = z * 10.0
            f.write(f'{x_ang:10.4f}{y_ang:10.4f}{z_ang:10.4f} {element:3s}  0  0  0  0  0  0  0  0  0  0  0  0\n')
        
        # Bond block
        for bond in bonds:
            a1, a2, order = bond
            f.write(f'{a1:3d}{a2:3d}{order:3d}  0  0  0  0\n')
        
        # Properties (empty)
        f.write('M  END\n')
        
        # End of file
        f.write('$$$$\n')

def main():
    gro_file = 'RNEMD/conf_23.gro'
    sdf_file = 'CNFD_Membrane_Permeability_Data/inputs/structures/CNFD.sdf'
    
    print(f'Reading CNF atoms from {gro_file}...')
    atoms = read_gro_cnf_atoms(gro_file)
    print(f'Found {len(atoms)} atoms')
    
    # Print atom info
    for i, atom in enumerate(atoms[:5]):
        print(f'  {i+1}: {atom["name"]} {atom["element"]} ({atom["x"]:.3f}, {atom["y"]:.3f}, {atom["z"]:.3f})')
    
    print('Guessing bonds...')
    bonds = guess_bonds(atoms, max_bond_length=0.18)  # 1.8 Å
    print(f'Found {len(bonds)} bonds')
    
    # Create output directory
    import os
    os.makedirs(os.path.dirname(sdf_file), exist_ok=True)
    
    print(f'Writing SDF to {sdf_file}...')
    write_sdf(atoms, bonds, sdf_file)
    print('Done.')
    
    # Also create a SMILES file
    smiles = 'c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2'
    smiles_file = 'CNFD_Membrane_Permeability_Data/inputs/structures/CNFD.smiles'
    with open(smiles_file, 'w') as f:
        f.write(smiles + '\n')
    print(f'SMILES written to {smiles_file}')

if __name__ == '__main__':
    main()