"""
descriptografar.py

Reverte a simulacao de ransomware: le a chave salva em lab_chave.key
e decifra os arquivos .cifrado dentro de lab/, restaurando os nomes
e conteudos originais. So opera dentro de lab/.
"""

from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_LAB = (PASTA_PROJETO / "lab").resolve()
ARQUIVO_CHAVE = PASTA_PROJETO / "lab_chave.key"
EXTENSAO_CIFRADA = ".cifrado"
NOTA_RESGATE = PASTA_LAB / "LEIA-ME-RESGATE.txt"


def arquivo_e_seguro(caminho: Path) -> bool:
    try:
        caminho.resolve().relative_to(PASTA_LAB)
    except ValueError:
        return False
    return True


def descriptografar_arquivos():
    if not ARQUIVO_CHAVE.exists():
        print(f"Chave nao encontrada em {ARQUIVO_CHAVE}.")
        print("Sem a chave, os arquivos nao podem ser recuperados (isso e proposital).")
        return

    chave = ARQUIVO_CHAVE.read_bytes()
    fernet = Fernet(chave)

    arquivos_restaurados = 0
    arquivos_com_erro = 0

    for item in PASTA_LAB.iterdir():
        if item.is_dir():
            continue
        if item.suffix != EXTENSAO_CIFRADA:
            continue
        if not arquivo_e_seguro(item):
            print(f"BLOQUEADO (fora de lab/): {item}")
            continue

        conteudo_cifrado = item.read_bytes()
        try:
            conteudo_original = fernet.decrypt(conteudo_cifrado)
        except InvalidToken:
            print(f"ERRO ao decifrar {item.name}: chave invalida ou arquivo corrompido.")
            arquivos_com_erro += 1
            continue

        nome_original = item.with_suffix("")
        nome_original.write_bytes(conteudo_original)
        item.unlink()

        print(f"  restaurado: {item.name} -> {nome_original.name}")
        arquivos_restaurados += 1

    if NOTA_RESGATE.exists():
        NOTA_RESGATE.unlink()
        print(f"Nota de resgate removida: {NOTA_RESGATE.name}")

    print(f"\nTotal restaurado: {arquivos_restaurados} arquivo(s).")
    if arquivos_com_erro:
        print(f"Arquivos com erro: {arquivos_com_erro}")


if __name__ == "__main__":
    descriptografar_arquivos()