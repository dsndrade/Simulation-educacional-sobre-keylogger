# Simulacao educacional sobre keylogger e ransomware

Projeto em Python para estudos defensivos sobre captura de eventos do teclado, criptografia simetrica e identificacao de comportamento suspeito em ambiente controlado.

> [!IMPORTANT]
> Utilize somente em equipamento proprio ou com autorizacao explicita. Nao capture senhas, mensagens privadas, dados pessoais ou informacoes confidenciais. Os exemplos de ransomware devem ser usados apenas em arquivos ficticios e isolados. Finalize os testes rapidamente e exclua logs, chaves e arquivos de teste.

## Objetivos

Este laboratorio permite observar:

- captura de eventos do teclado;
- registro de letras, numeros e simbolos;
- diferenca entre teclas comuns e teclas especiais;
- criacao de um arquivo de texto com entradas digitadas;
- uso da biblioteca Fernet para criptografia simetrica;
- alteracoes em arquivos dentro de um ambiente isolado;
- sinais defensivos associados ao uso de listeners de teclado;
- riscos de persistencia e exposicao de logs;
- indicadores associados a scripts de criptografia maliciosa.

## Estrutura atual

```text
simulacao-ransomware-keylogger/
├── KEYLOGGER/
│   ├── keylogger.pyw
│   └── Keylogger_email.py
├── RANSOMWARE/
│   ├── ransomware.py
│   ├── descriptografar.py
│   └── arquivos bacanudos.txt
├── .gitignore
└── README.md
```

### `KEYLOGGER/keylogger.pyw`

Versao principal local do programa. Ela utiliza `pynput`, identifica caracteres e grava os dados em `log.txt`.

Esta versao deve registrar somente letras, numeros e simbolos. Teclas especiais podem ser ignoradas ou, caso tenham sido tratadas manualmente, nao devem representar dados digitados.

### `KEYLOGGER/Keylogger_email.py`

Versao experimental com tentativa de envio dos dados por email via SMTP. O codigo atual inclui configurações de email e pode apresentar erros de sintaxe ou de estrutura.

> [!CAUTION]
> Nao execute esta variante com credenciais reais. O email e a senha existentes devem ser revogados ou substituidos antes de qualquer uso. Prefira variaveis de ambiente e nunca publique credenciais no repositorio.

### `log.txt`

Arquivo gerado durante os testes. Pode conter dados sensiveis e esta listado no `.gitignore`.

### `RANSOMWARE/ransomware.py`

Demonstracao simplificada de criptografia de arquivos com a biblioteca Fernet. O codigo gera uma chave local, criptografa arquivos encontrados no diretorio indicado e cria uma nota de resgate educativa.

> [!WARNING]
> A execucao desse modulo pode alterar permanentemente arquivos. Nao execute o programa no diretorio com dados reais. Use somente uma copia isolada de arquivos ficticios e mantenha uma copia segura de cada chave criada durante os testes.

Chaves com a extensao `.key` e arquivos sensiveis de teste sao ignorados pelo Git.

### `RANSOMWARE/descriptografar.py`

Script complementar que procura arquivos criptografados no diretorio informado e tenta descriptografa-los com a chave fornecida. Sem argumentos, ele usa a pasta `RANSOMWARE` e procura `chave.key` na raiz do projeto.

Execucao com os caminhos padrao:

```powershell
python RANSOMWARE/descriptografar.py
```

Execucao informando o diretorio e a chave:

```powershell
python RANSOMWARE/descriptografar.py "RANSOMWARE" "chave.key"
```

O script ignora `ransomware.py`, `descriptografar.py`, arquivos `.key` e caches `.pyc`. A descriptografia falha com uma mensagem informativa quando o arquivo foi criptografado por outra chave.

## Requisitos

- Windows
- Python 3
- Biblioteca `pynput`
- Biblioteca `cryptography`

## Instalacao

Na raiz do projeto:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pynput cryptography
```

Para confirmar que o modulo foi instalado:

```powershell
python -c "from pynput import keyboard; print('pynput instalado corretamente')"
```

## Executando a versao local

Execute o programa na raiz do projeto:

```powershell
python KEYLOGGER/keylogger.pyw
```

As entradas imprimiveis podem ser adicionadas ao arquivo:

```text
C:\Projetos\simulacao-ransomware-keylogger\log.txt
```

O caminho fica no diretório raiz do projeto.

## Interrompendo a execucao

Se o programa estiver aberto em um terminal, use `Ctrl+C`.

Quando houver um listener com encerramento por Escape, pressione `Esc`.

No Windows, processos Python ativos tambem podem ser consultados com:

```powershell
Get-Process python
```

Nao encerre todos os processos Python por nome se houver outras aplicacoes importantes em execucao.

## Comportamento esperado

| Item | Resultado esperado |
|---|---|
| Letras | Registradas |
| Numeros | Registrados |
| Simbolos | Registrados |
| Espaco | Pode ser registrado como caractere |
| Backspace | Ignorado ou indicado sem registrar a tecla especial |
| Enter | Ignorado |
| Tab | Ignorado |
| Escape | Ignorado ou usado para encerrar |
| Shift, Ctrl e Alt | Ignorados |

O objetivo da versao atual nao e registrar marcadores como `[BACKSPACE]`, `[ENTER]` ou `[ESCAPE]`, mas apenas os caracteres realmente digitados.

## Variantes

### Captura local

Exemplo:

```powershell
python KEYLOGGER/keylogger.pyw
```

Os dados ficam em disco no arquivo `log.txt`.

### Captura com envio por email

Arquivo:

```text
KEYLOGGER/Keylogger_email.py
```

Esta variante combina captura com SMTP e possui riscos maiores. Nao deve ser usada em contas reais sem:

- autorizacao escrita;
- dados ficticios;
- destino conhecido;
- credenciais externas ao codigo;
- plano de exclusao dos registros.

Antes do uso, remova valores reais e configure um metodo seguro de credenciais.

## Roteiro de teste

Use somente texto ficticio.

1. Abra o terminal na raiz do projeto.
2. Execute o programa local.
3. Digite `teste 123 !`.
4. Pressione `Backspace`, `Enter` e `Escape`.
5. Finalize o processo.
6. Abra `log.txt`.

Resultado esperado para a nova regra de captura:

```text
teste 123 !
```

As teclas especiais nao devem aparecer como `[BACKSPACE]`, `[ENTER]` ou `[ESCAPE]`.

## Detecção defensiva

Possiveis sinais incluem:

- processo carregando `pynput`;
- listener associado a eventos globais de teclado;
- abertura frequente de um arquivo em modo de adicao;
- criacao ou modificacao inesperada de `log.txt`;
- tentativa de comunicacao SMTP;
- execucao de scripts Python em segundo plano;
- arquivos `.pyw` em execucao sem janela de terminal.

Em um laboratorio defensivo, registre:

- processo responsavel;
- conta do Windows que executou o script;
- arquivos alterados;
- horario de inicio e termino;
- conexoes de rede criadas;
- comandos utilizados;
- eventual persistencia no sistema.

## Riscos e limitacoes

- o arquivo de log nao possui criptografia;
- o log nao possui controle de acesso proprio;
- pode registrar dados digitados involuntariamente;
- Backspace nao deve ser utilizado para apagar texto ja gravado no arquivo;
- a implementacao nao distingue qual aplicativo recebeu o teclado;
- a variante de email pode conter credenciais expostas;
- scripts `.pyw` podem executar sem interface visivel;
- antivirus e controles de endpoint podem bloquear ou alertar sobre a execucao.

## Verificacao de sintaxe

Para verificar os arquivos sem executar a captura:

```powershell
python -m py_compile KEYLOGGER/keylogger.pyw
python -m py_compile KEYLOGGER/Keylogger_email.py
```

## Limpeza

Interrompa a execucao e remova os logs:

```powershell
Remove-Item -Force log.txt -ErrorAction SilentlyContinue
```

Remova o ambiente virtual quando nao for mais necessario:

```powershell
deactivate
Remove-Item -Recurse -Force .venv
```

## Segurança

- use dados exclusivamente ficticios;
- nao compartilhe o `log.txt`;
- nao publique senhas ou tokens;
- revogue imediatamente credenciais expostas;
- remova logs apos os testes;
- preserve evidencias quando o uso fizer parte de uma investigacao autorizada;
- execute apenas em laboratorio ou com autorizacao escrita.

