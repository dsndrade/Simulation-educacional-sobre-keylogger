
from pathlib import Path
from datetime import datetime

PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_LAB = PASTA_PROJETO / "lab"
ARQUIVO_REGISTRO = PASTA_LAB / "registro_teclado_simulado.txt"


def registrar_entrada(texto: str):
    """Acrescenta uma linha com data/hora e o texto digitado pelo usuario."""
    momento = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linha = f"[{momento}] {texto}\n"

    with open(ARQUIVO_REGISTRO, "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)


def executar_simulacao():
    PASTA_LAB.mkdir(exist_ok=True)

    print("=== SIMULACAO EDUCACIONAL DE KEYLOGGER ===")
    print("Este programa so registra o que VOCE digitar aqui, nesta janela.")
    print("Nada e capturado fora desta janela. Digite 'sair' para encerrar.\n")

    while True:
        texto = input("Digite algo (ou 'sair' para encerrar): ")

        if texto.strip().lower() == "sair":
            print("\nEncerrando a simulacao.")
            break

        registrar_entrada(texto)
        print(f"  [registrado em {ARQUIVO_REGISTRO.name}]")

    print(f"\nArquivo de registro: {ARQUIVO_REGISTRO}")


if __name__ == "__main__":
    executar_simulacao()