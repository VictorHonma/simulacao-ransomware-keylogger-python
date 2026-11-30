# 🛡️ Simulação de Malwares com Python — Ransomware e Keylogger (Fins Educacionais)

Projeto desenvolvido como desafio prático do bootcamp/curso da **[Digital Innovation One (DIO)](https://www.dio.me/)**, com o objetivo de compreender, na prática, o funcionamento de ameaças digitais — e, principalmente, como se proteger delas.

> ⚠️ **Aviso importante:** este repositório contém **simulações educacionais** de Ransomware e Keylogger, executadas **exclusivamente em ambiente controlado e local**, utilizando arquivos de teste criados pelo próprio autor. Nenhum dos scripts foi desenvolvido, testado ou distribuído com intenção de causar dano, infectar terceiros ou acessar sistemas sem autorização. O objetivo é **100% didático**: entender o funcionamento técnico dessas ameaças para saber identificá-las, mitigá-las e se defender delas.
>
> **Este código não deve ser executado em máquinas, redes ou contas de terceiros, nem fora de um ambiente de testes isolado.**

---

## 📋 Sobre o desafio

O desafio propõe a implementação de dois exemplos clássicos de malware vistos em cursos de cibersegurança:

- **Ransomware simulado**: criptografa arquivos de teste e depois os descriptografa, gerando uma mensagem de "resgate".
- **Keylogger simulado**: captura teclas digitadas e salva em um arquivo `.txt`, com envio automático por e-mail.

Mais do que reproduzir o código, o objetivo é **refletir sobre como esses ataques funcionam na prática** e quais medidas de defesa existem contra eles.

---

## 📁 Estrutura do repositório

```
.
├── keylogger/
│   ├── keylogger.pyw          # Captura de teclas e grava em log.txt
│   ├── keylogger_email.py     # Captura de teclas + envio periódico do log por e-mail
│   ├── teste_email.py         # Script auxiliar para testar o envio de e-mail (SMTP)
│   └── log.txt                # Arquivo onde as teclas capturadas são registradas
│
├── malware/
│   ├── ransoware.py            # Gera chave, localiza arquivos e os criptografa (Fernet)
│   └── test_file/
│       ├── chave.key           # Chave de criptografia gerada (Fernet)
│       ├── conteudo_confi      # Arquivo de teste criptografado
│       ├── senhas              # Arquivo de teste criptografado
│       ├── Leia Isso.txt       # Mensagem de "resgate" gerada após a criptografia
│       ├── descriptografar.py  # Script que reverte a criptografia usando a chave
│       └── restaurados/        # Pasta onde os arquivos descriptografados são salvos
│
├── images/                     # Capturas de tela do funcionamento dos scripts
└── README.md
```

---

## 🔐 1. Ransomware Simulado

Simula o comportamento de um ransomware real, porém **sem nenhum tipo de propagação, persistência ou comunicação com servidores externos** — tudo acontece em uma pasta local de testes (`test_file/`).

**Fluxo de funcionamento (`ransoware.py`):**
1. Gera uma chave de criptografia simétrica com a biblioteca [`cryptography`](https://cryptography.io/) (algoritmo **Fernet**) e a salva em `chave.key`.
2. Percorre a pasta `test_file/` em busca de arquivos para criptografar (ignorando o próprio script e a chave).
3. Criptografa cada arquivo encontrado, sobrescrevendo seu conteúdo original.
4. Gera um arquivo `Leia Isso.txt` simulando uma **nota de resgate**, como as usadas por ransomwares reais para extorquir a vítima.

**Reversão (`descriptografar.py`):**
- Carrega a chave salva em `chave.key`.
- Localiza os arquivos criptografados e os decifra com `Fernet.decrypt()`.
- Salva os arquivos originais recuperados na pasta `restaurados/`.
- Trata o erro `InvalidToken`, que ocorreria na vida real se a vítima tentasse usar uma chave incorreta (ou não pagasse o resgate).

> 💡 **O que isso demonstra na prática:** ransomwares reais costumam usar criptografia forte e assimétrica/simétrica para impedir o acesso aos dados da vítima, condicionando a recuperação ao pagamento de um resgate (geralmente em criptomoedas). A principal diferença para um ataque real é que aqui a chave nunca sai da máquina e o "resgate" é apenas texto educativo.

---

## ⌨️ 2. Keylogger Simulado

Simula a captura de teclas digitadas pelo usuário, técnica usada por atacantes para roubar senhas, dados bancários e informações sensíveis.

**`keylogger.pyw`:**
- Usa a biblioteca [`pynput`](https://pypi.org/project/pynput/) para capturar cada tecla pressionada.
- Grava as teclas no arquivo `log.txt`, tratando teclas especiais (espaço, enter, tab, backspace, esc) e ignorando modificadores (Shift, Ctrl, Alt, Caps Lock) para um log mais limpo.
- A extensão `.pyw` evita a abertura de um console visível ao rodar no Windows — uma técnica real usada para tornar o processo mais discreto.

**`keylogger_email.py`:**
- Mantém a captura de teclas em memória (variável `log`).
- A cada intervalo de tempo definido (via `threading.Timer`), envia o conteúdo capturado por e-mail usando `smtplib` e `email.mime`, limpando o log após o envio.
- Simula a etapa de **exfiltração de dados**, em que o invasor recebe remotamente as informações capturadas sem precisar acessar a máquina da vítima novamente.

**`teste_email.py`:** script usado apenas para validar o envio de e-mail via SMTP antes de integrá-lo ao keylogger.

> 🔒 **Nota de segurança:** as credenciais de e-mail (endereço e senha de aplicativo) usadas durante os testes **não estão incluídas neste repositório** e foram removidas/revogadas antes da publicação. Em qualquer reaproveitamento deste código, as credenciais devem ser carregadas por variáveis de ambiente (`os.environ`) ou arquivo `.env` — **nunca escritas diretamente no código-fonte**, especialmente em repositórios públicos.

> 💡 **O que isso demonstra na prática:** keyloggers reais costumam rodar silenciosamente, se ocultar de antivírus (técnicas de ofuscação/anti-debug) e persistir no sistema (iniciando com o boot). O envio por e-mail/FTP/servidor remoto é uma das formas mais comuns de exfiltração de dados roubados.

---

## 🛡️ Reflexão sobre Defesa e Prevenção

Construir essas simulações deixa claro por que certas boas práticas de segurança são tão recomendadas. Abaixo, um resumo das principais defesas contra os dois tipos de ameaça:

### Contra Ransomware
- **Backups regulares e offline** (ou com versionamento), que permitem restaurar arquivos sem depender do atacante.
- **Antivírus/EDR atualizados**, capazes de detectar comportamento de criptografia em massa de arquivos.
- **Princípio do menor privilégio**: usuários e processos com permissões mínimas necessárias reduzem o alcance de um ataque.
- **Segmentação de rede**, dificultando a propagação lateral do ransomware entre máquinas.
- **Atualização de sistemas e aplicativos**, fechando vulnerabilidades conhecidas usadas como porta de entrada.

### Contra Keyloggers
- **Antivírus e anti-malware** com monitoramento de comportamento (não apenas assinatura).
- **Autenticação multifator (MFA)**, que reduz o impacto do roubo de senha, já que o atacante ainda precisaria de um segundo fator.
- **Teclados virtuais** para dados sensíveis em máquinas não confiáveis.
- **Firewall e monitoramento de rede**, para identificar conexões de saída suspeitas (como envio de dados a servidores desconhecidos).
- **Gerenciadores de senha com preenchimento automático**, que não exigem digitação manual da senha.

### Defesa em geral
- **Sandboxing**: executar arquivos suspeitos em ambientes isolados antes de permitir sua execução na máquina real (é exatamente assim que este projeto foi testado).
- **Conscientização do usuário**: a maioria dos ataques ainda depende de engenharia social (phishing, anexos maliciosos, links falsos) para conseguir a execução inicial do malware.
- **Princípio de defesa em profundidade (defense in depth)**: nenhuma camada de segurança é suficiente sozinha — a combinação de várias é o que realmente protege.

---

## 🧰 Tecnologias e bibliotecas utilizadas

- [Python 3](https://docs.python.org/3/)
- [`cryptography`](https://cryptography.io/) (Fernet) — criptografia simétrica
- [`pynput`](https://pypi.org/project/pynput/) — captura de eventos de teclado
- [`smtplib`](https://docs.python.org/3/library/smtplib.html) / `email.mime` — envio de e-mails
- `os`, `pathlib`, `threading` — manipulação de arquivos e agendamento de tarefas

---

## ▶️ Como executar (ambiente controlado)

> Execute **somente em uma máquina/VM de testes**, nunca em um ambiente de produção ou de terceiros.

```bash
# Instalar dependências
pip install cryptography pynput

# Rodar a simulação de ransomware
python malware/ransoware.py

# Reverter a criptografia
python malware/test_file/descriptografar.py

# Rodar o keylogger (apenas localmente, com log em arquivo)
python keylogger/keylogger.pyw

# Rodar o keylogger com envio por e-mail
# (configure as credenciais via variável de ambiente antes de executar)
python keylogger/keylogger_email.py
```

---

## 🖼️ Capturas de tela

As imagens abaixo mostram a execução dos scripts no ambiente de testes:

| Estrutura do projeto | Ransomware em execução |
|---|---|
| ![Estrutura do projeto](images/estrutura-projeto.png) | ![Execução do ransomware](images/execucao-ransomware.png) |

| Arquivos descriptografados | Keylogger capturando teclas |
|---|---|
| ![Descriptografia](images/descriptografia.png) | ![Keylogger](images/keylogger-captura.png) |

| E-mail recebido com o log capturado |
|---|
| ![E-mail recebido](images/email-recebido.png) |

---

## 🎓 Aprendizados

Este projeto permitiu:
- Entender, na prática, como ransomwares usam criptografia para sequestrar dados e extorquir vítimas.
- Compreender como keyloggers capturam e exfiltram informações sensíveis.
- Perceber como pequenos descuidos (como credenciais no código-fonte) podem se tornar vulnerabilidades reais.
- Refletir sobre a importância de backups, MFA, sandboxing e conscientização como camadas de defesa.

---

## 📜 Licença e uso responsável

Este projeto é disponibilizado **apenas para fins educacionais**, como parte de um desafio do bootcamp da DIO. O autor não se responsabiliza por qualquer uso indevido deste código fora de ambientes controlados e autorizados.

---

**Desenvolvido por:** *[seu nome aqui]*
**Curso:** Digital Innovation One (DIO)
