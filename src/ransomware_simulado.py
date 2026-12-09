
from pathlib import Path
from cryptography.fernet import Fernet

# ---- Limites de seguranca -------------------------------------------------
PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_LAB = (PASTA_PROJETO / "lab").resolve()
ARQUIVO_CHAVE = PASTA_PROJETO / "lab_chave.key"
EXTENSAO_CIFRADA = ".cifrado"
NOTA_RESGATE = PASTA_LAB / "LEIA-ME-RESGATE.txt"

TEXTO_NOTA = """\
=== SIMULACAO EDUCACIONAL - NENHUM DADO REAL FOI AFETADO ===

Este e um exercicio academico sobre o funcionamento de ransomware.
Os arquivos desta pasta de laboratorio foram cifrados com Fernet
(criptografia simetrica) apenas para fins de estudo.

Em um ataque REAL, uma nota como esta exigiria pagamento em criptomoeda
para a suposta devolucao dos arquivos. Aqui nao ha cobranca nenhuma:
a chave de descriptografia esta salva no arquivo lab_chave.key,
na pasta do projeto, e pode ser usada a qualquer momento com o script
descriptografar.py.
"""


def arquivo_e_seguro_para_cifrar(caminho: Path) -> bool:
    try:
        caminho.resolve().relative_to(PASTA_LAB)
    except ValueError:
        return False
    return True


def cifrar_arquivos():
    if not PASTA_LAB.exists():
        print("Pasta lab/ nao encontrada. Rode primeiro: python src\\criar_laboratorio.py")
        return

    chave = Fernet.generate_key()
    ARQUIVO_CHAVE.write_bytes(chave)
    fernet = Fernet(chave)
    print(f"Chave salva em: {ARQUIVO_CHAVE}")

    arquivos_cifrados = 0
    for item in PASTA_LAB.iterdir():
        if item.is_dir():
            continue
        if item.name == ".gitkeep":
            continue
        if item.suffix == EXTENSAO_CIFRADA:
            continue

        if not arquivo_e_seguro_para_cifrar(item):
            print(f"BLOQUEADO (fora de lab/): {item}")
            continue

        conteudo_original = item.read_bytes()
        conteudo_cifrado = fernet.encrypt(conteudo_original)

        novo_nome = item.with_suffix(item.suffix + EXTENSAO_CIFRADA)
        novo_nome.write_bytes(conteudo_cifrado)
        item.unlink()

        print(f"  cifrado: {item.name} -> {novo_nome.name}")
        arquivos_cifrados += 1

    NOTA_RESGATE.write_text(TEXTO_NOTA, encoding="utf-8")

    print(f"\nTotal cifrado: {arquivos_cifrados} arquivo(s).")
    print(f"Nota de resgate criada: {NOTA_RESGATE.name}")


if __name__ == "__main__":
    resposta = input(
        "Isto vai cifrar os arquivos de DEMONSTRACAO em lab/. Continuar? (digite SIM): "
    )
    if resposta.strip().upper() == "SIM":
        cifrar_arquivos()
    else:
        print("Operacao cancelada.")