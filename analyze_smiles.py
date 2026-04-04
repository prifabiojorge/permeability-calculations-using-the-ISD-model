#!/usr/bin/env python3
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
"""
Analyze SMILES string to count atoms.
Simple parser that counts elements.
"""

import re

def count_atoms_in_smiles(smiles):
    """Count atoms in SMILES string."""
    # Remove stereochemistry markers
    smiles_clean = re.sub(r'\[[^]]*\]', 'X', smiles)  # Replace [xxx] with X
    
    # Count elements
    elements = {}
    i = 0
    while i < len(smiles_clean):
        char = smiles_clean[i]
        
        # Check for two-letter elements
        if i + 1 < len(smiles_clean):
            two_char = char + smiles_clean[i+1]
            if two_char in ['Cl', 'Br', 'Si', 'Li', 'Na', 'Mg', 'Al', 'Ca', 'Fe']:
                elements[two_char] = elements.get(two_char, 0) + 1
                i += 2
                continue
        
        # Single letter elements (uppercase)
        if char.isupper():
            # Check if next char is lowercase (like 'Na' already handled)
            if char in 'BCFHIKNOPSUVWY':
                elements[char] = elements.get(char, 0) + 1
            i += 1
        elif char == 'X':  # Our placeholder for complex atoms
            # Count as carbon for simplicity
            elements['C'] = elements.get('C', 0) + 1
            i += 1
        else:
            i += 1  # Skip lowercase (bond symbols, parentheses, etc.)
    
    return elements

def main():
    smiles = 'c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2'
    print(f'SMILES: {smiles}')
    
    # Count atoms
    elements = count_atoms_in_smiles(smiles)
    
    print('\nAtom counts from SMILES:')
    total = 0
    for elem, count in sorted(elements.items()):
        print(f'  {elem}: {count}')
        total += count
    
    print(f'\nTotal atoms: {total}')
    
    # Calculate molecular weight (approximate)
    atomic_weights = {'C': 12.01, 'H': 1.008, 'O': 16.00, 'N': 14.01}
    mw = 0
    for elem, count in elements.items():
        mw += count * atomic_weights.get(elem, 12.0)  # default 12 for unknown
    
    print(f'Approximate MW: {mw:.2f} Da')
    
    # Compare with MOL2
    print('\nMOL2 file has: 15 C, 3 O, 10 H')
    print('Formula from MOL2: C15H10O3')
    print('MW from MOL2 formula: {:.2f} Da'.format(15*12.01 + 10*1.008 + 3*16.00))
    print('\nManuscript MW: 226.23 Da (C14H10O3)')

if __name__ == '__main__':
    main()