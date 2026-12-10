# Análise Defensiva

Este documento resume os conceitos de segurança defensiva estudados neste projeto, com base nos experimentos de simulação de ransomware e keylogger.

## 1. Como antivírus e firewalls identificam ameaças

### Antivírus

- **Detecção por assinatura**: compara arquivos com um banco de "impressões digitais" de malwares conhecidos. Rápida, mas inútil contra ameaças novas ou levemente modificadas. No nosso experimento, cada execução do `ransomware_simulado.py` gera uma chave e um conteúdo cifrado diferentes, então não existe uma assinatura fixa para reconhecer.
- **Detecção heurística**: analisa características suspeitas no código (uso incomum de criptografia, tentativas de ocultação). Pode identificar variantes novas, mas gera mais falsos positivos.
- **Detecção comportamental**: monitora o que os programas fazem em tempo real (quantos arquivos abrem, se trocam extensões em massa). É a abordagem mais eficaz contra ransomware, pois o padrão de cifrar dezenas de arquivos em segundos é muito distinto do uso normal.

### Firewall

Controla conexões de rede, não o conteúdo de arquivos. Um ransomware ou keylogger real geraria tráfego de rede incomum ao tentar enviar dados ao atacante. Nossos simuladores não fazem nenhuma conexão de rede, por desenho.

## 2. Sandboxing

Uma sandbox é um ambiente isolado onde um programa suspeito pode rodar sem risco ao sistema real (por exemplo, uma máquina virtual sem acesso à rede real nem aos arquivos do usuário).

O projeto aplicou o mesmo princípio de forma manual: o `ransomware_simulado.py` só opera dentro da pasta `lab/`, graças à função `arquivo_e_seguro_para_cifrar`, que verifica se cada arquivo está dentro desse diretório antes de qualquer ação.

**Limitação importante**: essa trava depende da lógica correta do próprio código. Uma sandbox real impede o acesso fisicamente, por isolamento do sistema operacional, mesmo que o programa tente burlar a regra. Código defensivo bem escrito reduz riscos, mas não substitui isolamento real.

## 3. Indicadores de Comprometimento (IoCs)

### Ransomware
- Muitos arquivos trocando de extensão rapidamente
- Alto uso de CPU/disco sem explicação
- Nota de resgate (arquivo de texto repetido em várias pastas)
- Exclusão de cópias de sombra do Windows (Shadow Copies)
- Conexões de rede para endereços desconhecidos

### Keylogger