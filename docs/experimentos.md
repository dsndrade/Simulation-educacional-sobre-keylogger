# Experimentos Realizados

Este documento descreve, em ordem, os experimentos práticos realizados neste projeto.

## Ambiente

- Sistema operacional: Windows 11
- Linguagem: Python 3.14
- Bibliotecas: `cryptography` (Fernet), `pathlib`, `datetime` (todas da biblioteca padrão, exceto `cryptography`)
- Ambiente virtual isolado (`.venv`), para não afetar o Python do sistema

## 1. Criação do laboratório fictício

Script: `src/criar_laboratorio.py`

Cria 5 arquivos de texto/CSV com conteúdo inteiramente inventado (relatório financeiro fictício, lista de clientes fictícia, anotações, senhas fictícias e um diário fictício) dentro da pasta `lab/`. Nenhum dado real é usado. Essa pasta é a única área onde os experimentos seguintes atuam.

## 2. Demonstração de criptografia com Fernet

Script: `src/demo_fernet.py`

Demonstra, apenas com texto em memória (nenhum arquivo é lido ou alterado):

- Geração de uma chave simétrica aleatória
- Cifragem de uma mensagem de exemplo
- Decifragem com a chave correta
- Tentativa de decifragem com uma chave errada, resultando em erro `InvalidToken`

**Observação importante**: a cada execução, a chave gerada e o texto cifrado resultante são diferentes, mesmo cifrando a mesma mensagem. Isso ocorre porque o Fernet gera uma chave aleatória nova a cada `generate_key()`, e cada operação `encrypt()` embute um valor aleatório (IV) e um timestamp no token produzido. Essa característica explica por que a detecção de ransomware não pode se basear em "assinaturas" de conteúdo cifrado, e sim em comportamento.

Captura de tela: `imagens/01-demo-fernet.png`

## 3. Simulação de ransomware (cifragem)

Script: `src/ransomware_simulado.py`

Cifra todos os arquivos dentro de `lab/` usando Fernet, renomeando-os com a extensão adicional `.cifrado` (ex.: `diario.txt` vira `diario.txt.cifrado`), e cria uma nota de resgate fictícia (`LEIA-ME-RESGATE.txt`) explicando que se trata de uma simulação educacional.

Medidas de segurança incorporadas:
- A chave de cifragem é salva em `lab_chave.key` **antes** de cifrar qualquer arquivo, para nunca perder o acesso
- O script só cifra arquivos cuja localização, após resolução do caminho absoluto, esteja dentro da pasta `lab/` (função `arquivo_e_seguro_para_cifrar`)
- É necessária confirmação explícita do usuário (digitar "SIM") antes de qualquer ação
- O arquivo `lab_chave.key` está listado no `.gitignore` e nunca é publicado no repositório

## 4. Simulação de ransomware (descriptografia)

Script: `src/descriptografar.py`

Lê a chave salva em `lab_chave.key` e reverte a cifragem: decifra cada arquivo `.cifrado`, restaura o nome original e remove a nota de resgate. Também inclui a mesma trava de segurança de caminho da etapa anterior.

**Teste de cenário de falha realizado**: ao remover deliberadamente o arquivo `lab_chave.key` antes de rodar o script de descriptografia, o script informa que a recuperação é impossível sem a chave, replicando em pequena escala a situação de uma vítima real sem backup.

## 5. Simulação de keylogger (captura voluntária)

Script: `src/keylogger_simulado.py`

Registra em `lab/registro_teclado_simulado.txt` apenas o texto digitado voluntariamente pelo usuário, com data e hora, quando o próprio script solicita uma entrada via `input()`. O programa:

- Sempre exibe uma janela de terminal visível
- Não captura teclas fora desta janela
- Não executa em segundo plano
- Não realiza nenhuma conexão de rede
- Encerra quando o usuário digita "sair"

Essa limitação é proposital e demonstra a diferença entre um registro de entrada controlado (como formulários e campos de senha legítimos fazem) e um keylogger malicioso real, que usa mecanismos de baixo nível do sistema operacional (hooks de teclado) para capturar entradas de qualquer programa, geralmente de forma oculta e com envio de dados pela rede.

## Resumo das limitações propositais do projeto

| Limitação | Motivo |
|---|---|
| Scripts operam apenas dentro de `lab/` | Impede qualquer efeito sobre arquivos reais do usuário |
| Nenhuma conexão de rede em nenhum script | Remove a capacidade de exfiltração de dados |
| Chave de cifragem sempre salva localmente, nunca perdida de propósito | Garante reversibilidade total do experimento |
| Keylogger só registra entrada voluntária, via `input()` | Impede captura de dados fora do controle do usuário |
| Confirmação explícita exigida antes de cifrar arquivos | Evita execução acidental |