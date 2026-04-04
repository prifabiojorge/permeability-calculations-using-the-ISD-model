import sys
from rdkit import Chem

def fix_mol2_file(input_file, output_file):
    """Corrige um arquivo MOL2 para compatibilidade com o CGenFF."""

    # Carrega a molécula do arquivo MOL2, removendo informações de hidrogênio
    # para permitir uma nova percepção de ligação pelo RDKit.
    mol = Chem.MolFromMol2File(input_file, removeHs=False)

    if mol is None:
        print(f"Erro: Não foi possível carregar a molécula de '{input_file}'. Verifique o formato do arquivo.", file=sys.stderr)
        sys.exit(1)

    # Renomeia os átomos para garantir nomes únicos, o que é um requisito comum
    # para muitos programas de modelagem molecular e pode evitar erros de análise.
    for i, atom in enumerate(mol.GetAtoms()):
        atom.SetProp("molAtomMapNumber", str(i + 1))

    # Usa o RDKit para perceber anéis e aromaticidade. Esta etapa é crucial para
    # atribuir as ordens de ligação corretas, especialmente para sistemas cíclicos e aromáticos.
    Chem.SanitizeMol(mol)

    # Gera o bloco MOL2 com as informações de ligação e átomo corrigidas.
    # O RDKit irá gerar automaticamente as ordens de ligação corretas.
    mol_block = Chem.MolToMol2Block(mol)

    # Escreve o bloco MOL2 corrigido para o arquivo de saída.
    with open(output_file, 'w') as f:
        f.write(mol_block)

    print(f"Arquivo MOL2 corrigido salvo em: '{output_file}'")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 fix_mol2_for_cgenff.py input.mol2 output.mol2", file=sys.stderr)
        sys.exit(1)

    input_mol2 = sys.argv[1]
    output_mol2 = sys.argv[2]

    fix_mol2_file(input_mol2, output_mol2)
