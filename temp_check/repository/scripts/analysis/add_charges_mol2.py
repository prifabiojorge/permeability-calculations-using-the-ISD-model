#!/usr/bin/env python3
"""
Adicionar cargas CHELPG a um arquivo MOL2
==========================================
Entrada: MOL2 sem cargas (do ACPYPE/CGenFF)
Saída: MOL2 com cargas CHELPG incluídas
"""

import sys

# Cargas CHELPG (na ordem dos átomos em CNFD_opt.xyz)
CHELPG_CHARGES = [
    -0.010212,   # 0: C
    -0.107124,   # 1: C
    0.250123,    # 2: C
    -0.290185,   # 3: C
    0.459307,    # 4: C
    0.403116,    # 5: C
    -0.318975,   # 6: O
    0.305433,    # 7: C
    0.015561,    # 8: C
    -0.272775,   # 9: C
    -0.124140,   # 10: C
    -0.070130,   # 11: C
    -0.027953,   # 12: C
    -0.163625,   # 13: C
    -0.103594,   # 14: C
    -0.069632,   # 15: C
    -0.461475,   # 16: O
    -0.533469,   # 17: O
    0.049523,    # 18: H
    0.070063,    # 19: H
    0.159265,    # 20: H
    0.134884,    # 21: H
    0.090409,    # 22: H
    0.062058,    # 23: H
    0.124024,    # 24: H
    0.156610,    # 25: H
    0.149073,    # 26: H
    0.123837     # 27: H
]

def add_charges_to_mol2(input_file, output_file, charges):
    """
    Adiciona cargas CHELPG a um arquivo MOL2
    
    Procura pela seção @<TRIPOS>ATOM e modifica as cargas
    """
    
    with open(input_file, 'r') as f:
        lines = f.readlines()
    
    output_lines = []
    in_atom_section = False
    atom_count = 0
    
    for i, line in enumerate(lines):
        # Detectar início da seção ATOM
        if '@<TRIPOS>ATOM' in line:
            in_atom_section = True
            output_lines.append(line)
            continue
        
        # Detectar fim da seção ATOM (nova seção)
        if in_atom_section and line.startswith('@<TRIPOS>'):
            in_atom_section = False
            output_lines.append(line)
            continue
        
        # Processar linhas de átomo
        if in_atom_section and line.strip():
            parts = line.split()
            
            # Formato MOL2 de átomo (mínimo 7 campos):
            # atom_id name x y z type subst_id subst_name [charge]
            if len(parts) >= 7:
                try:
                    atom_id = int(parts[0])
                    
                    # Verificar se atom_id está dentro do intervalo de cargas
                    if atom_id - 1 < len(charges):
                        charge = charges[atom_id - 1]
                        
                        # Reconstruir linha com nova carga
                        # Formato: 7 primeiros campos + carga
                        new_line = (
                            f"{parts[0]:>7} "
                            f"{parts[1]:<4} "
                            f"{parts[2]:>10} "
                            f"{parts[3]:>10} "
                            f"{parts[4]:>10} "
                            f"{parts[5]:<5} "
                            f"{parts[6]:>5} "
                        )
                        
                        # Adicionar nome de subst se existir (8º campo)
                        if len(parts) > 7:
                            new_line += f"{parts[7]:>5} "
                        
                        # Adicionar carga
                        new_line += f"{charge:>10.6f}\n"
                        
                        output_lines.append(new_line)
                        atom_count += 1
                        continue
                except (ValueError, IndexError):
                    pass
            
            output_lines.append(line)
        else:
            output_lines.append(line)
    
    # Escrever arquivo de saída
    with open(output_file, 'w') as f:
        f.writelines(output_lines)
    
    print(f"✅ Cargas CHELPG adicionadas!")
    print(f"   Input:  {input_file}")
    print(f"   Output: {output_file}")
    print(f"   Átomos processados: {atom_count}")
    print(f"   Cargas adicionadas: {len(charges)}")
    
    return atom_count == len(charges)

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 add_charges_mol2.py input.mol2 [output.mol2]")
        print("\nExemplo:")
        print("  python3 add_charges_mol2.py CNFD.mol2 CNFD_with_charges.mol2")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else input_file.replace('.mol2', '_charged.mol2')
    
    print("=" * 70)
    print("ADICIONAR CARGAS CHELPG A MOL2")
    print("=" * 70)
    
    success = add_charges_to_mol2(input_file, output_file, CHELPG_CHARGES)
    
    print("\n" + "=" * 70)
    if success:
        print("✅ SUCESSO! Arquivo pronto para CGenFF!")
        print(f"\nPróximo passo:")
        print(f"  1. Upload em CGenFF: https://cgenff.umaryland.edu/")
        print(f"  2. Arquivo: {output_file}")
    else:
        print("⚠️  Número de átomos não corresponde!")
        print(f"   Esperado: {len(CHELPG_CHARGES)} átomos")
        print(f"   Verificar estrutura do MOL2")
    print("=" * 70)

if __name__ == '__main__':
    main()
