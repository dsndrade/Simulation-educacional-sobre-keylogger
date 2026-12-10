# Simulação de Ransomware e Keylogger — Projeto Educacional

Projeto acadêmico de cibersegurança com o objetivo de **compreender o funcionamento** de ransomware e keylogger por meio de simulações controladas e totalmente reversíveis, para aprender a identificar e prevenir essas ameaças.


## Objetivo

Entender, na prática e na teoria, como ransomware e keyloggers funcionam, para poder reconhecer seus indicadores e aplicar medidas de prevenção e mitigação — sem jamais implementar uma ferramenta capaz de causar dano real.

## Estrutura do repositório

```
simulacao-ransomware-keylogger/
├── src/
│   ├── criar_laboratorio.py       # Cria os arquivos ficticios de teste
│   ├── demo_fernet.py             # Demonstracao de criptografia Fernet
│   ├── ransomware_simulado.py     # Cifra os arquivos de lab/ (com trava de seguranca)
│   ├── descriptografar.py         # Reverte a cifragem usando a chave salva
│   └── keylogger_simulado.py      # Registra apenas entrada voluntaria do usuario
├── lab/                           # Pasta de laboratorio (gerada pelo script, nao versionada)
├── docs/
│   ├── analise-defensiva.md       # Deteccao, sandboxing, IoCs, prevencao
│   └── experimentos.md            # Descricao detalhada de cada experimento
├── imagens/                       # Capturas de tela dos experimentos
├── .gitignore
└── README.md
```

## Como executar

### Pré-requisitos

- Python 3.10 ou superior
- Git

### 1. Clonar o repositório

```powershell
git clone https://github.com/dsndrade/simulacao-ransomware-keylogger.git
cd simulacao-ransomware-keylogger
```

### 2. Criar e ativar o ambiente virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```powershell
python -m pip install cryptography
```

### 4. Criar o laboratório de testes

```powershell
python src\criar_laboratorio.py
```

### 5. Executar a demonstração de criptografia

```powershell
python src\demo_fernet.py
```

### 6. Executar a simulação de ransomware

```powershell
python src\ransomware_simulado.py
```

Digite `SIM` quando solicitado. Os arquivos em `lab/` serão cifrados e uma nota de resgate fictícia será criada.

### 7. Reverter a simulação

```powershell
python src\descriptografar.py
```

### 8. Executar o simulador de keylogger

```powershell
python src\keylogger_simulado.py
```

Digite o que quiser e finalize com `sair`. O registro fica em `lab/registro_teclado_simulado.txt`.

## Capturas de tela

| Demonstração de criptografia Fernet | Ransomware simulado cifrando arquivos |
|---|---|
| ![Demo Fernet](imagens/01-demo-fernet.png) | ![Ransomware cifrado](imagens/02-ransomware-cifrado.png) |

| Nota de resgate fictícia | Keylogger simulado em execução |
|---|---|
| ![Nota de resgate](imagens/03-nota-resgate.png) | ![Keylogger simulado](imagens/04-keylogger-simulado.png) |

## Documentação complementar

- [Análise defensiva](docs/analise-defensiva.md): como antivírus e firewalls detectam ameaças, sandboxing, indicadores de comprometimento (IoCs) e estratégias de prevenção
- [Experimentos realizados](docs/experimentos.md): descrição detalhada de cada etapa prática do projeto

## Resumo da análise de riscos

| Ameaça | Como funciona na prática real | O que este projeto demonstra, de forma segura |
|---|---|---|
| Ransomware | Cifra arquivos em massa e exige pagamento para a chave de descriptografia | Cifragem reversível de arquivos fictícios, com chave sempre preservada localmente |
| Keylogger | Captura teclas digitadas em qualquer programa, geralmente de forma oculta, e envia os dados pela rede | Registro apenas de entrada voluntária, digitada pelo próprio usuário na janela do programa, sem rede e sem ocultação |

Para a análise completa, com indicadores de comprometimento e estratégias de prevenção, veja [docs/analise-defensiva.md](docs/analise-defensiva.md).

## Limitações propositais do projeto

- Os scripts operam exclusivamente dentro da pasta `lab/`, com verificação de caminho antes de qualquer ação
- Nenhum script realiza conexões de rede
- A chave de cifragem (`lab_chave.key`) nunca é publicada no repositório (bloqueada pelo `.gitignore`) e nunca é perdida de propósito, garantindo reversibilidade total
- O keylogger não implementa captura global de teclado, execução oculta ou persistência no sistema


## Conclusão

Este projeto, desenvolvido no contexto do bootcamp da DIO em parceria com o Santander, permitiu experimentar na prática um tema que antes era conhecido apenas de forma teórica: o funcionamento interno de ransomware e keyloggers. Ter a oportunidade de construir, executar e reverter essas simulações em um ambiente controlado tornou conceitos abstratos de criptografia e captura de dados muito mais concretos, facilitando e ampliando o meu conhecimento.

Um dos aprendizados centrais do projeto foi perceber como a criptografia simétrica com Fernet torna a cifragem praticamente irreversível sem a posse da chave correta: cada execução gera uma chave e um resultado diferentes, o que, no contexto de um ataque real, explica por que vítimas sem backup ficam reféns do atacante.

Na simulação do keylogger, a diferença mais relevante identificada foi o consentimento e a transparência. O simulador construído registra apenas o que o próprio usuário digita, de forma visível e voluntária, enquanto um keylogger malicioso real captura dados de qualquer programa, de forma oculta e sem conhecimento da vítima. Essa distinção, vivida na prática, reforça por que consentimento e visibilidade são critérios centrais para diferenciar ferramentas legítimas de ameaças reais.

Entre os quatro blocos de análise defensiva estudados, as estratégias de prevenção e mitigação se destacaram como o conhecimento mais aplicável ao dia a dia, tanto para um usuário comum quanto para um futuro profissional de TI. Compreender a importância de backups regulares, do princípio do menor privilégio e de outras medidas básicas permite reconhecer falhas e brechas que antes passavam despercebidas.

Por fim, o processo de construção do projeto também trouxe aprendizado técnico além do conteúdo de cibersegurança: erros de indentação em Python, problemas ao salvar arquivos e falhas de configuração no ambiente fizeram parte do caminho. Resolver cada um desses obstáculos, em vez de desistir diante deles, reforçou a importância de depurar problemas com calma e atenção, uma habilidade tão relevante quanto o conteúdo técnico em si para qualquer projeto de desenvolvimento de software.

## Autor

Dante da Silva Andrade Sampaio

 **Observação***

  Neste projeto foi utilizado como copiloto a Inteligencia Artificial Claude, onde a mesma foi utilizada para tirar dúvidas de comandos, resolver algums problemas, resumir e explicar algums trechos e etc, nada foi feito 100% vibecode.