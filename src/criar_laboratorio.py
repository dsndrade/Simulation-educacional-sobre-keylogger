

from pathlib import Path

# Descobre a pasta do projeto a partir da localizacao deste script.
# __file__ = caminho deste arquivo (src/criar_laboratorio.py)
# .parent  = sobe um nivel (src -> raiz do projeto)
PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_LAB = PASTA_PROJETO / "lab"

# Dicionario: nome do arquivo -> conteudo ficticio
ARQUIVOS_DEMO = {
    "relatorio_financeiro.txt": (
        "RELATORIO FICTICIO - EMPRESA EXEMPLO LTDA\n"
        "Receita do trimestre: R$ 100.000,00 (valor inventado)\n"
        "Despesas do trimestre: R$ 60.000,00 (valor inventado)\n"
    ),
    "lista_clientes.csv": (
        "id,nome,cidade\n"
        "1,Cliente Ficticio A,Cidade Exemplo\n"
        "2,Cliente Ficticio B,Cidade Exemplo\n"
        "3,Cliente Ficticio C,Cidade Exemplo\n"
    ),
    "anotacoes.txt": (
        "Anotacoes de teste.\n"
        "Este arquivo existe apenas para o laboratorio de criptografia.\n"
    ),
    "senhas_ficticias.txt": (
        "Usuario: usuario_exemplo\n"
        "Senha: NAO-E-UMA-SENHA-REAL\n"
    ),
    "diario.txt": (
        "Querido diario, hoje estudei ciberseguranca defensiva.\n"
        "(Texto inventado para o experimento.)\n"
    ),
}


def criar_laboratorio():
    """Cria a pasta lab/ (se nao existir) e grava os arquivos de demonstracao."""
    PASTA_LAB.mkdir(exist_ok=True)

    print(f"Pasta do laboratorio: {PASTA_LAB}")
    for nome, conteudo in ARQUIVOS_DEMO.items():
        caminho = PASTA_LAB / nome
        caminho.write_text(conteudo, encoding="utf-8")
        print(f"  criado: {nome}")

    print(f"\nTotal: {len(ARQUIVOS_DEMO)} arquivos ficticios criados.")


# So executa quando rodamos este arquivo diretamente (python criar_laboratorio.py)
if __name__ == "__main__":
    criar_laboratorio()