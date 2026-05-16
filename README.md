# Prompt Optimization Toolkit — E-commerce CX

Este projeto consiste em uma ferramenta de linha de comando (CLI) desenvolvida em módulos estruturados em Python. O objetivo do toolkit é testar, medir e comparar sistematicamente a eficiência, o custo e a qualidade de quatro técnicas de engenharia de prompt (*Zero-Shot, Few-Shot, Chain-of-Thought e Role Prompting*) aplicadas ao modelo open-source `gpt-oss:120b` focado no domínio de e-commerce e Customer Experience (CX).

## Estrutura do Repositório

```text
prompt-toolkit/
├── README.md               # Como instalar e rodar o projeto
├── requirements.txt        # Dependências do projeto (pip)
├── .env.example            # Exemplo de variáveis de ambiente
├── main.py                 # Ponto de entrada — executa o toolkit
├── src/
│   ├── __init__.py
│   ├── llm_client.py       # Conexão com Ollama API (Aula 05)
│   ├── prompt_builder.py   # Montar prompts por anatomia (Aula 05)
│   ├── techniques.py       # 4 técnicas: ZS, FS, CoT, Role (Aulas 06+07)
│   ├── tasks.py            # Tarefas do domínio: classificação, extração... (Aula 08)
│   ├── evaluator.py        # Medir qualidade, tokens e consistência
│   └── report.py           # Gerar tabelas e gráficos comparativos
├── data/
│   ├── inputs.json         # 5+ inputs reais por tarefa de negócio
│   └── examples.json       # Exemplos estáticos para a técnica Few-Shot
├── prompts/
│   ├── system_prompts.json # Personas para role prompting (Aula 07)
│   └── templates.json      # Templates de prompt por tarefa
├── output/
│   ├── resultados.csv      # Tabela bruta com todas as métricas coletadas
│   └── graficos/           # PNGs dos gráficos gerados (Acurácia, Custo e Temperatura)
└── docs/
    └── CP02_Triage+.pdf # Documentação final do projeto (Relatório)

Instalação e Configuração
1. Pré-requisitos
    Certifique-se de ter o Python 3.10 ou superior instalado na sua máquina, além do Ollama rodando localmente com o modelo baixado:

    ollama run gpt-oss:120b

2. Clonar o Repositório e Configurar o Ambiente
No terminal, navegue até a pasta do projeto e crie um ambiente virtual isolado (venv):

    2.1 Entrar na pasta do projeto
    cd prompt-toolkit

    2.2 Criar o ambiente virtual
    python -m venv venv

    2.3 Ativar o ambiente virtual (Linux/macOS)
    source venv/bin/activate

    2.4 Ativar o ambiente virtual (Windows)
    venv\Scripts\activate

3. Instalar as Dependências Obrigatórias
Com o ambiente virtual ativo, instale todas as bibliotecas necessárias mapeadas no arquivo requirements.txt:

    pip install -r requirements.txt

4. Configurar as Variáveis de Ambiente
Copie o arquivo .env.example criando um novo arquivo chamado .env na raiz do projeto:

    cp .env.example .env

    Certifique-se de que o arquivo .env contenha as seguintes chaves de configuração para a API local:

    OLLAMA_API_URL=http://localhost:11434/api/generate
    LLM_MODEL=gpt-oss:120b

Como Executar o Projeto:
Execute o arquivo principal na raiz do projeto:

    python main.py