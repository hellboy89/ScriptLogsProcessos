# 📋 ScriptLogsProcessos

> Monitor de processos para servidores Windows. Registra, em arquivos de log diários, **quais programas cada usuário abre** — ideal para auditoria de acesso em servidores de terminal (RDP / Terminal Server).

---

## 🎯 O que a aplicação faz

O script roda continuamente em segundo plano e, a cada **5 segundos**, varre todos os processos em execução na máquina. Sempre que detecta um processo **novo** (que ainda não havia sido registrado), ele grava uma linha no log do dia contendo:

- 🕒 **Data e hora** em que o processo foi detectado
- 👤 **Usuário** que abriu o processo
- ⚙️ **Nome do processo** (executável)
- 📂 **Diretório** de onde o executável foi iniciado

Tudo isso é salvo em arquivos `.txt` organizados **por dia**, facilitando a auditoria de qual usuário utilizou qual programa em cada servidor.

### Por que isso é útil?

Em ambientes com vários usuários acessando o mesmo servidor (Terminal Server / RDP), saber **quem abriu o quê e quando** é fundamental para:

- 🔍 Auditoria e rastreabilidade de acessos
- 🐞 Investigação de problemas e comportamentos suspeitos
- 📊 Entender quais aplicações são realmente utilizadas

---

## 🧠 Como funciona (resumo técnico)

A linha registrada no log é montada exatamente neste formato:

```
{dataHora} => Usuario: {usuario} => Processo: {processo} => Diretorio: {diretorio}
```

Trecho do código responsável por montar e gravar a mensagem:

![Código que monta a mensagem salva no log](image_exemplos/codigo_mensagem_salva_txt.png)

### Filtros inteligentes

Para evitar poluir os logs com processos internos do Windows e serviços, o script ignora:

- **Processos do sistema e serviços** — ex.: `svchost`, `csrss`, `dwm`, `RuntimeBroker`, `smartscreen`, `explorer`, `postgres`, `sqlservr`, entre muitos outros (lista de padrões com curinga `*nome*`).
- **Usuários do sistema** — `SYSTEM`, `SISTEMA` e `DWM`.

Assim, somente os processos **relevantes** abertos por usuários reais são registrados.

### Controle de duplicidade

O script mantém em memória o conjunto de processos já registrados na varredura anterior. Um processo só é gravado novamente no log se tiver sido **fechado e reaberto**, evitando linhas repetidas a cada ciclo.

---

## 🖼️ Exemplos

### 📁 Arquivos de log organizados por dia

Cada dia gera um arquivo `LogProcessos_DD-MM-AAAA.txt` na pasta de logs:

![Pasta com os arquivos de log por dia](image_exemplos/logs_pasta.png)

### 📄 Conteúdo de um arquivo de log

Cada linha mostra data/hora, usuário, processo e o diretório do executável:

![Conteúdo de um arquivo de log](image_exemplos/logs_conteudo_txt.png)

---

## 🚀 Como usar

### 1. Pré-requisitos

- **Windows**
- **Python 3.x**

### 2. Instalação das dependências

```bash
pip install -r requirements.txt
```

> A única dependência é a biblioteca [`psutil`](https://pypi.org/project/psutil/), usada para listar os processos em execução.

### 3. Configuração do diretório de logs

Por padrão, os logs são gravados em:

```
C:\script\logs\AcessosServidores\TXTs\
```

Esse caminho está definido na variável `diretorio` dentro do script. Você pode alterá-lo conforme a sua necessidade:

```python
diretorio = r"C:\script\logs\AcessosServidores\TXTs\"
```

> ⚠️ Certifique-se de que a pasta de destino exista antes de executar o script.

### 4. Execução

```bash
python teste101-2_registraLogProcessos.py
```

O script ficará em execução contínua, gravando novos processos a cada 5 segundos. Para encerrar, use `Ctrl + C`.

> 💡 **Dica:** para capturar processos de **todos os usuários** em um servidor, execute o script com privilégios de **administrador**.

---

## ⚙️ Personalização

| O que ajustar | Onde / Como |
|---|---|
| **Intervalo de varredura** | Altere `time.sleep(5)` (em segundos) |
| **Pasta dos logs** | Altere a variável `diretorio` |
| **Processos ignorados** | Adicione/remova padrões na lista `processos_ignorados` (use `*nome*` para curinga) |
| **Usuários ignorados** | Edite a lista `usuarios_ignorados` |

---

## 📂 Estrutura do projeto

```
ScriptLogsProcessos/
├── teste101-2_registraLogProcessos.py   # Script principal
├── requirements.txt                     # Dependências
├── README.md                            # Este arquivo
└── image_exemplos/                      # Imagens usadas no README
    ├── logs_pasta.png
    ├── logs_conteudo_txt.png
    └── codigo_mensagem_salva_txt.png
```

---

## 📝 Observações

- A aplicação foi pensada para rodar em **servidores Windows** (incluindo ambientes de Terminal Server / RDP).
- Os logs são salvos em **UTF-8**.
- Processos que o usuário atual não tem permissão para inspecionar são ignorados silenciosamente (`AccessDenied`).
