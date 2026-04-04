import re
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil

def count_atoms_in_smiles(smiles):
    # Remove isotope numbers, charges, brackets, and special symbols
    # Keep only element symbols
    # Simple approach: iterate through string, detect element symbols
    # Element symbols: one or two letters, first uppercase, second lowercase
    # Also aromatic atoms: c, n, o, s, etc. (lowercase) count as C, N, O, S
    # Skip numbers, dots, =, -, #, :, /, \, @, +, -, digits, parentheses, brackets
    # But need to handle implicit hydrogens? Not needed for counting explicit atoms.
    # This SMILES includes explicit hydrogens? No H in SMILES.
    # So we only count non-hydrogen atoms.
    
    # Map aromatic lowercase to element symbols
    aromatic_map = {'c': 'C', 'n': 'N', 'o': 'O', 's': 'S', 'p': 'P'}
    
    i = 0
    counts = {}
    length = len(smiles)
    while i < length:
        ch = smiles[i]
        # Skip digits, dots, symbols
        if ch in '0123456789.=#:/-\\@+':
            i += 1
            continue
        # Skip parentheses and brackets (but inside brackets are atoms)
        if ch in '()[]':
            i += 1
            continue
        # Check for two-letter element symbol
        if i + 1 < length and ch.isupper() and smiles[i+1].islower():
            elem = ch + smiles[i+1]
            i += 2
        elif ch.isupper():
            elem = ch
            i += 1
        elif ch.islower():
            # aromatic atom
            elem = aromatic_map.get(ch, ch.upper())
            i += 1
        else:
            # unknown
            i += 1
            continue
        counts[elem] = counts.get(elem, 0) + 1
    
    return counts

if __name__ == '__main__':
    smiles = "c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2"
    print("SMILES:", smiles)
    counts = count_atoms_in_smiles(smiles)
    print("Non-H atom counts:", counts)
    # Estimate molecular weight (without hydrogens)
    atomic_weights = {'C': 12.011, 'O': 15.999, 'N': 14.007}
    mw_noH = sum(cnt * atomic_weights.get(elem, 0) for elem, cnt in counts.items())
    print(f"MW without H: {mw_noH:.2f} Da")
    # The SMILES has no explicit H, but we can estimate hydrogen count using valence rules.
    # For simplicity, we can use RDKit if available, else approximate.
    # Let's try to compute using a simple valence assumption: each carbon has 4 bonds, etc.
    # Too complex. We'll just report non-H counts.
    # Let's also compute formula from SMILES using rdkit if possible.
    try:
        from rdkit import Chem
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            formula = Chem.rdMolDescriptors.CalcMolFormula(mol)
            print(f"Formula from RDKit: {formula}")
            mw = Chem.rdMolDescriptors.CalcExactMolWt(mol)
            print(f"Exact MW from RDKit: {mw:.2f} Da")
    except ImportError:
        print("RDKit not available.")