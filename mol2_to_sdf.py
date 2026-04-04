#!/usr/bin/env python3
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
"""
Convert MOL2 to SDF format.
Simple converter that preserves atom and bond information.
"""

def read_mol2(mol2_file):
    """Read MOL2 file and extract atoms and bonds."""
    atoms = []
    bonds = []
    
    with open(mol2_file, 'r') as f:
        lines = f.readlines()
    
    section = None
    for line in lines:
        line = line.strip()
        if line.startswith('@<TRIPOS>'):
            section = line[9:].lower()
            continue
        
        if not line:
            continue
        
        if section == 'molecule':
            # Header info
            pass
        elif section == 'atom':
            parts = line.split()
            if len(parts) >= 6:
                atom_id = int(parts[0])
                atom_name = parts[1]
                x = float(parts[2])
                y = float(parts[3])
                z = float(parts[4])
                atom_type = parts[5]
                # Sometimes there's charge
                charge = 0.0
                if len(parts) >= 9:
                    try:
                        charge = float(parts[8])
                    except:
                        pass
                
                # Determine element from atom name
                element = atom_name[0]  # First character
                if element.isdigit():
                    element = atom_name[1] if len(atom_name) > 1 else 'C'
                
                atoms.append({
                    'id': atom_id,
                    'name': atom_name,
                    'element': element,
                    'x': x,
                    'y': y,
                    'z': z,
                    'charge': charge
                })
        
        elif section == 'bond':
            parts = line.split()
            if len(parts) >= 4:
                bond_id = int(parts[0])
                atom1 = int(parts[1])
                atom2 = int(parts[2])
                bond_type = parts[3]
                # Convert bond type to integer
                if bond_type == 'ar':
                    bond_order = 4  # Aromatic
                elif bond_type == '1':
                    bond_order = 1
                elif bond_type == '2':
                    bond_order = 2
                elif bond_type == '3':
                    bond_order = 3
                else:
                    bond_order = 1  # Default
                
                bonds.append({
                    'atom1': atom1,
                    'atom2': atom2,
                    'order': bond_order,
                    'type': bond_type
                })
    
    return atoms, bonds

def write_sdf(atoms, bonds, output_file, mol_name="CNFD"):
    """Write SDF file."""
    with open(output_file, 'w') as f:
        # Header
        f.write(f'{mol_name}\n')
        f.write('  Generated from MOL2 file\n')
        f.write('\n')
        
        # Counts line
        f.write(f'{len(atoms):3d}{len(bonds):3d}  0  0  0  0  0  0  0  0  1 V2000\n')
        
        # Atom block
        for atom in atoms:
            x, y, z = atom['x'], atom['y'], atom['z']
            element = atom['element']
            # MOL2 coordinates are already in Angstrom
            f.write(f'{x:10.4f}{y:10.4f}{z:10.4f} {element:3s}  0  0  0  0  0  0  0  0  0  0  0  0\n')
        
        # Bond block
        for bond in bonds:
            a1, a2, order = bond['atom1'], bond['atom2'], bond['order']
            f.write(f'{a1:3d}{a2:3d}{order:3d}  0  0  0  0\n')
        
        # Properties (empty)
        f.write('M  END\n')
        
        # End of file
        f.write('$$$$\n')

def main():
    mol2_file = 'cnfd.mol2'
    sdf_file = 'CNFD_Membrane_Permeability_Data/inputs/structures/CNFD.sdf'
    
    print(f'Reading {mol2_file}...')
    atoms, bonds = read_mol2(mol2_file)
    
    print(f'Found {len(atoms)} atoms and {len(bonds)} bonds')
    
    # Quick check of structure
    print('\nAtom types:')
    elements = {}
    for atom in atoms:
        elements[atom['element']] = elements.get(atom['element'], 0) + 1
    
    for elem, count in elements.items():
        print(f'  {elem}: {count}')
    
    print('\nWriting SDF...')
    write_sdf(atoms, bonds, sdf_file)
    print(f'Saved to {sdf_file}')
    
    # Also generate InChI if possible (not now)
    print('\nNote: For stereochemistry information, use Open Babel:')
    print('  obabel cnfd.mol2 -O CNFD.sdf --gen3D')

if __name__ == '__main__':
    main()