import sys
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
import os

def parse_mol2(filepath):
    """Parse MOL2 file and return atom counts."""
    elements = []
    in_atom_section = False
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('@<TRIPOS>ATOM'):
                in_atom_section = True
                continue
            elif line.startswith('@<TRIPOS>'):
                in_atom_section = False
                continue
            if in_atom_section and line:
                parts = line.split()
                if len(parts) >= 6:
                    atom_type = parts[5]
                    # atom_type can be like 'C.ar', 'C.2', 'O.2', 'C.3', 'H'
                    # Extract element symbol (first character)
                    elem = atom_type[0]
                    elements.append(elem)
    return elements

def count_elements(elements):
    counts = {}
    for e in elements:
        counts[e] = counts.get(e, 0) + 1
    return counts

def compute_mw(counts):
    atomic_weights = {'C': 12.011, 'H': 1.008, 'O': 15.999, 'N': 14.007}
    mw = 0.0
    for elem, cnt in counts.items():
        mw += atomic_weights.get(elem, 0.0) * cnt
    return mw

if __name__ == '__main__':
    mol2_path = 'cnfd.mol2'
    if not os.path.exists(mol2_path):
        print(f"File {mol2_path} not found.")
        sys.exit(1)
    
    elements = parse_mol2(mol2_path)
    counts = count_elements(elements)
    print("Atom counts from MOL2:", counts)
    print("Total atoms:", len(elements))
    
    mw = compute_mw(counts)
    print(f"Molecular weight: {mw:.2f} Da")
    
    # Also try to read SMILES
    smiles_path = 'CNFD_Membrane_Permeability_Data/inputs/structures/CNFD.smiles'
    if os.path.exists(smiles_path):
        with open(smiles_path, 'r') as f:
            smiles = f.read().strip()
        print(f"SMILES: {smiles}")
        # Try to import rdkit
        try:
            from rdkit import Chem
            mol = Chem.MolFromSmiles(smiles)
            if mol:
                formula = Chem.rdMolDescriptors.CalcMolFormula(mol)
                print(f"Formula from SMILES (RDKit): {formula}")
                mw_rdkit = Chem.rdMolDescriptors.CalcExactMolWt(mol)
                print(f"Exact MW from SMILES: {mw_rdkit:.2f} Da")
            else:
                print("RDKit failed to parse SMILES")
        except ImportError:
            print("RDKit not available for SMILES analysis")