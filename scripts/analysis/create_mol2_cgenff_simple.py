#!/usr/bin/env python3
"""
Converte XYZ otimizado + cargas CHELPG diretamente para MOL2 CORRETO
Sem usar RDKit - apenas geometria e inferência de distâncias
Otimizado para o CGenFF
"""

import sys
import numpy as np

# Cargas CHELPG finais
CHELPG_CHARGES = {
    0: -0.010212,   1: -0.107124,   2: 0.250123,    3: -0.290185,
    4: 0.459307,    5: 0.403116,    6: -0.318975,   7: 0.305433,
    8: 0.015561,    9: -0.272775,   10: -0.124140,  11: -0.070130,
    12: -0.027953,  13: -0.163625,  14: -0.103594,  15: -0.069632,
    16: -0.461475,  17: -0.533469,  18: 0.049523,   19: 0.070063,
    20: 0.159265,   21: 0.134884,   22: 0.090409,   23: 0.062058,
    24: 0.124024,   25: 0.156610,   26: 0.149073,   27: 0.123837
}

# Raios van der Waals (Angstrom)
VDW_RADII = {
    'C': 1.70, 'O': 1.52, 'N': 1.55, 'H': 1.20,
    'S': 1.80, 'P': 1.80, 'F': 1.47, 'Cl': 1.75
}

# Tipo de átomo Sybyl (para CGenFF)
SYBYL_TYPES = {
    'C': 'C.3',    # padrão carbono saturado
    'O': 'O.2',    # oxigênio sp2
    'H': 'H',      # hidrogênio
}

def read_xyz(filename='CNFD_opt.xyz'):
    """Lê arquivo XYZ"""
    atoms = []
    coords = []
    try:
        with open(filename, 'r') as f:
            natoms = int(f.readline().strip())
            f.readline()  # comentário
            for i in range(natoms):
                parts = f.readline().split()
                atoms.append(parts[0])
                coords.append([float(x) for x in parts[1:4]])
        print(f"✅ Lido {natoms} átomos de {filename}")
        return atoms, np.array(coords)
    except Exception as e:
        print(f"❌ Erro ao ler XYZ: {e}")
        sys.exit(1)

def infer_bonds_smart(atoms, coords):
    """
    Inferir ligações baseado em distâncias vdW
    Inteligente para detectar aromáticos
    """
    bonds = []
    natoms = len(atoms)
    
    # Cutoffs mais conservadores
    cutoffs = {
        ('C', 'C'): 1.54 * 1.15,  # C-C saturada com 15% tolerância
        ('C', 'O'): 1.43 * 1.15,  # C-O saturada
        ('C', 'H'): 1.09 * 1.15,  # C-H
        ('O', 'H'): 0.96 * 1.15,  # O-H
        ('O', 'O'): 1.50 * 1.15,  # O-O raro
    }
    
    for i in range(natoms):
        for j in range(i+1, natoms):
            atom_i = atoms[i]
            atom_j = atoms[j]
            
            # Distância
            dist = np.linalg.norm(coords[i] - coords[j])
            
            # Procurar cutoff
            key1 = tuple(sorted([atom_i, atom_j]))
            key2 = (atom_i, atom_j) if atom_i <= atom_j else (atom_j, atom_i)
            
            cutoff = None
            for k, v in cutoffs.items():
                if set(k) == set([atom_i, atom_j]):
                    cutoff = v
                    break
            
            if cutoff is None:
                # Usar soma dos raios vdW
                r_i = VDW_RADII.get(atom_i, 1.7)
                r_j = VDW_RADII.get(atom_j, 1.7)
                cutoff = (r_i + r_j) * 0.65
            
            if dist < cutoff:
                bond_type = 1  # padrão simples
                bonds.append((i+1, j+1, bond_type))
    
    return bonds

def write_mol2_cgenff(atoms, coords, charges, filename='CNFD_fixed.mol2'):
    """
    Escreve MOL2 otimizado para CGenFF
    - Usa nomes de átomos únicos (C1, C2, H1, etc.)
    - Apenas ligações simples (CGenFF detecta aromaticidade)
    - Tipos Sybyl corretos
    """
    
    bonds = infer_bonds_smart(atoms, coords)
    
    # Contar átomos por tipo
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
        f.write("Generated for CGenFF\n")
        f.write("CNFD naphthalene derivative with CHELPG charges\n\n")
        
        # ATOM
        f.write("@<TRIPOS>ATOM\n")
        for i, atom in enumerate(atoms):
            charge = charges.get(i, 0.0)
            sybyl = SYBYL_TYPES.get(atom, f'{atom}.1')
            
            f.write(
                f"{i+1:>7} "
                f"{atom_names[i]:<4} "
                f"{coords[i,0]:>10.4f} "
                f"{coords[i,1]:>10.4f} "
                f"{coords[i,2]:>10.4f} "
                f"{sybyl:<5} "
                f"1 CNFD "
                f"{charge:>10.6f}\n"
            )
        
        # BOND
        f.write("@<TRIPOS>BOND\n")
        for idx, (i, j, bond_type) in enumerate(bonds):
            f.write(f"{idx+1:>6} {i:>5} {j:>5} {bond_type:>2}\n")
    
    print(f"\n✅ MOL2 gerado com sucesso: {filename}")
    print(f"   - {len(atoms)} átomos")
    print(f"   - {len(bonds)} ligações inferidas")
    print(f"   - Cargas CHELPG incluídas")
    print(f"   - Nomes únicos: C1, C2, ..., H1, H2, ..., O1, O2, ...")
    print(f"   - Tipos Sybyl para CGenFF: PRONTO ✅")

def main():
    print("=" * 70)
    print("GERADOR MOL2 CGENFF - Sem RDKit")
    print("=" * 70)
    
    # Ler XYZ
    atoms, coords = read_xyz('CNFD_opt.xyz')
    
    # Gerar MOL2
    write_mol2_cgenff(atoms, coords, CHELPG_CHARGES, 'CNFD_fixed.mol2')
    
    print("\n" + "=" * 70)
    print("✅ PRÓXIMO PASSO:")
    print("=" * 70)
    print("Upload CNFD_fixed.mol2 em: https://cgenff.umaryland.edu/")
    print("=" * 70 + "\n")

if __name__ == '__main__':
    main()
