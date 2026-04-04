#!/usr/bin/env python3
"""
Criar arquivo MOL2 com cargas CHELPG para parametrização CGenFF
================================================================
Entrada: CNFD_opt.xyz (geometria otimizada)
         Cargas CHELPG (hardcoded ou lido de arquivo)
Saída: CNFD_chelpg.mol2 (pronto para upload CGenFF)

Uso: python3 create_mol2_chelpg.py

Autor: Researcher CNFD
Data: 19 Dec 2025
"""

import sys
import numpy as np
from datetime import datetime

# ============================================================================
# CARGAS CHELPG (Geradas com orca_chelpg CNFD_esp.gbw)
# ============================================================================
CHELPG_CHARGES = {
    0: -0.010212,   1: -0.107124,   2: 0.250123,    3: -0.290185,
    4: 0.459307,    5: 0.403116,    6: -0.318975,   7: 0.305433,
    8: 0.015561,    9: -0.272775,   10: -0.124140,  11: -0.070130,
    12: -0.027953,  13: -0.163625,  14: -0.103594,  15: -0.069632,
    16: -0.461475,  17: -0.533469,  18: 0.049523,   19: 0.070063,
    20: 0.159265,   21: 0.134884,   22: 0.090409,   23: 0.062058,
    24: 0.124024,   25: 0.156610,   26: 0.149073,   27: 0.123837
}

# Tipo de átomo Sybyl (para CGenFF - importante!)
SYBYL_TYPES = {
    'C': 'C.ar',  # Carbono aromático
    'O': 'O.2',   # Oxigênio sp2 (carbonila, ether, hydroxila)
    'H': 'H'      # Hidrogênio
}

# ============================================================================
# FUNÇÕES
# ============================================================================

def read_xyz(filename='CNFD_opt.xyz'):
    """
    Ler coordenadas de arquivo XYZ
    
    Formato XYZ:
        natoms
        comentário
        atom x y z
        ...
    """
    atoms = []
    coords = []
    
    try:
        with open(filename, 'r') as f:
            natoms = int(f.readline().strip())
            comment = f.readline().strip()  # não usado
            
            for i in range(natoms):
                parts = f.readline().split()
                if len(parts) < 4:
                    raise ValueError(f"Linha {i+2}: Formato inválido")
                
                atoms.append(parts[0])
                coords.append([float(x) for x in parts[1:4]])
        
        print(f"✅ Arquivo XYZ lido: {natoms} átomos")
        return atoms, np.array(coords)
    
    except FileNotFoundError:
        print(f"❌ ERRO: {filename} não encontrado")
        sys.exit(1)
    except ValueError as e:
        print(f"❌ ERRO ao ler {filename}: {e}")
        sys.exit(1)

def infer_bonds(atoms, coords, cutoffs=None):
    """
    Inferir ligações baseado em distâncias van der Waals
    
    Cutoffs padrão (Å):
    - C-C: 1.6
    - C-O: 1.5
    - C-H: 1.2
    - O-H: 1.0
    """
    if cutoffs is None:
        cutoffs = {
            ('C', 'C'): 1.65,
            ('C', 'O'): 1.55,
            ('C', 'H'): 1.25,
            ('O', 'H'): 1.05,
            ('O', 'O'): 1.6
        }
    
    bonds = []
    natoms = len(atoms)
    
    for i in range(natoms):
        for j in range(i+1, natoms):
            atom_i = atoms[i]
            atom_j = atoms[j]
            
            # Distância euclidiana
            dist = np.linalg.norm(coords[i] - coords[j])
            
            # Procurar cutoff apropriado
            key1 = (atom_i, atom_j)
            key2 = (atom_j, atom_i)
            cutoff = cutoffs.get(key1) or cutoffs.get(key2)
            
            if cutoff and dist < cutoff:
                # Determinar tipo de ligação (simplificado)
                bond_type = 1  # simples por padrão
                if dist < cutoff * 0.8 and atom_i in ['C', 'O'] and atom_j in ['C', 'O']:
                    bond_type = 2  # possível dupla
                
                bonds.append((i+1, j+1, bond_type))
    
    return bonds

def write_mol2(atoms, coords, charges, filename='CNFD_chelpg.mol2'):
    """
    Escrever arquivo MOL2 com cargas CHELPG
    
    Formato MOL2:
    - @<TRIPOS>MOLECULE: Info geral
    - @<TRIPOS>ATOM: Átomos com coords e cargas
    - @<TRIPOS>BOND: Ligações
    """
    
    # Inferir ligações
    bonds = infer_bonds(atoms, coords)
    
    with open(filename, 'w') as f:
        # ====== SEÇÃO MOLECULE ======
        f.write("@<TRIPOS>MOLECULE\n")
        f.write("CNFD\n")
        f.write(f"{len(atoms)} {len(bonds)}\n")  # átomos, ligações
        f.write("SMALL\nNO_CHARGES\n\n")
        f.write(f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("CHELPG charges from ORCA ESP calculation\n")
        
        # ====== SEÇÃO ATOM ======
        f.write("@<TRIPOS>ATOM\n")
        for i, atom in enumerate(atoms):
            charge = charges.get(i, 0.0)
            sybyl_type = SYBYL_TYPES.get(atom, f'{atom}.1')
            
            # Formato: atom_id name x y z type subst_id subst_name charge
            f.write(
                f"{i+1:>6} "
                f"{atom:<4} "
                f"{coords[i,0]:>10.4f} "
                f"{coords[i,1]:>10.4f} "
                f"{coords[i,2]:>10.4f} "
                f"{sybyl_type:<6} "
                f"{'1':>5} "
                f"{'CNFD':>3} "
                f"{charge:>10.4f}\n"
            )
        
        # ====== SEÇÃO BOND ======
        f.write("@<TRIPOS>BOND\n")
        for i, (atom1, atom2, bond_type) in enumerate(bonds):
            f.write(f"{i+1:>6} {atom1:>5} {atom2:>5} {bond_type:>2}\n")
    
    print(f"✅ Arquivo MOL2 criado: {filename}")
    print(f"   - {len(atoms)} átomos")
    print(f"   - {len(bonds)} ligações inferidas")
    print(f"   - Cargas CHELPG incluídas")
    print(f"   - Pronto para CGenFF!")

def validate_mol2(filename='CNFD_chelpg.mol2'):
    """
    Validar arquivo MOL2 gerado
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
        
        # Verificações básicas
        checks = {
            '@<TRIPOS>MOLECULE': 'Seção MOLECULE encontrada',
            '@<TRIPOS>ATOM': 'Seção ATOM encontrada',
            '@<TRIPOS>BOND': 'Seção BOND encontrada',
        }
        
        print(f"\n🔍 Validação de {filename}:")
        all_ok = True
        for check, msg in checks.items():
            if check in content:
                print(f"  ✅ {msg}")
            else:
                print(f"  ⚠️  {msg}")
                all_ok = False
        
        # Contar átomos e ligações
        lines = content.split('\n')
        natoms = 0
        nbonds = 0
        for i, line in enumerate(lines):
            if 'MOLECULE' in line:
                # Próxima linha tem natoms e nbonds
                if i+3 < len(lines):
                    parts = lines[i+3].split()
                    if len(parts) >= 2:
                        natoms, nbonds = int(parts[0]), int(parts[1])
        
        print(f"  📊 Átomos: {natoms}, Ligações: {nbonds}")
        
        return all_ok
    
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {filename}")
        return False

# ============================================================================
# MAIN
# ============================================================================

def main():
    print("=" * 70)
    print("GERADOR MOL2 COM CARGAS CHELPG PARA CGENFF")
    print("=" * 70)
    
    # 1. Ler XYZ
    print("\n[1/3] Lendo arquivo XYZ...")
    atoms, coords = read_xyz('CNFD_opt.xyz')
    
    # 2. Escrever MOL2
    print("\n[2/3] Escrevendo arquivo MOL2 com cargas CHELPG...")
    write_mol2(atoms, coords, CHELPG_CHARGES, 'CNFD_chelpg.mol2')
    
    # 3. Validar
    print("\n[3/3] Validando arquivo MOL2...")
    validate_mol2('CNFD_chelpg.mol2')
    
    print("\n" + "=" * 70)
    print("✅ CONCLUÍDO!")
    print("=" * 70)
    print("\nPróximos passos:")
    print("1. Upload CNFD_chelpg.mol2 em: https://cgenff.umaryland.edu/")
    print("2. Download CNFD.str (arquivo CHARMM stream)")
    print("3. Use cgenff_charmm2gmx.py para converter para GROMACS")
    print("\nComando de conversão:")
    print("python3 cgenff_charmm2gmx.py CNFD CNFD_chelpg.mol2 CNFD.str charmm36-jul2022.ff")
    print("=" * 70)

if __name__ == '__main__':
    main()
