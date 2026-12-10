from cryptography.fernet import Fernet, InvalidToken
import os
import sys


def carregar_chave(caminho_chave="chave.key"):
    with open(caminho_chave, "rb") as chave_arquivo:
        return chave_arquivo.read()


def descriptografar_arquivo(arquivo, chave):
    fernet = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados_criptografados = file.read()
    dados_descriptografados = fernet.decrypt(dados_criptografados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)


def encontrar_arquivos(diretorio):
    arquivos_ignorados = {
        "ransomware.py",
        "descriptografar.py",
    }
    lista = []
    for raiz, _, nomes_arquivos in os.walk(diretorio):
        for nome in nomes_arquivos:
            caminho = os.path.join(raiz, nome)
            if nome not in arquivos_ignorados and not nome.endswith((".key", ".pyc")):
                lista.append(caminho)
    return lista


def main():
    diretorio = sys.argv[1].strip() if len(sys.argv) > 1 else ""
    if not diretorio:
        diretorio = os.path.dirname(os.path.abspath(__file__))

    caminho_chave = sys.argv[2].strip() if len(sys.argv) > 2 else ""
    if not caminho_chave:
        caminho_chave = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "chave.key",
        )

    chave = carregar_chave(caminho_chave)
    for arquivo in encontrar_arquivos(diretorio):
        try:
            descriptografar_arquivo(arquivo, chave)
            print(f"Descriptografado: {arquivo}")
        except InvalidToken:
            print(f"Nao foi possivel descriptografar {arquivo}: chave invalida.")


if __name__ == "__main__":
    main()
