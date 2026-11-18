
# Chat com Documentos usando RAG, FAISS e LLM

Sistema de chat inteligente desenvolvido em Python que permite realizar perguntas em linguagem natural sobre documentos PDF, utilizando Inteligência Artificial, busca semântica e modelos de linguagem (LLMs).

O projeto implementa a técnica **RAG (Retrieval-Augmented Generation)**, combinando recuperação de informações com geração de respostas contextualizadas.

## Objetivo

Demonstrar, na prática, a construção de uma aplicação de Inteligência Artificial capaz de consultar documentos e responder perguntas com base em seu conteúdo.

O projeto explora conceitos importantes de desenvolvimento Backend e IA aplicada, incluindo:

- Processamento e extração de texto de documentos PDF.
- Divisão de documentos em chunks.
- Geração de embeddings semânticos.
- Indexação e busca vetorial com FAISS.
- Integração com modelos de linguagem através da API Groq.
- Engenharia de prompts.
- Gerenciamento de histórico de conversas.

## Como Funciona

O sistema utiliza um pipeline RAG composto pelas seguintes etapas:

1. Leitura dos arquivos PDF disponíveis na pasta `documentos/`.
2. Extração e limpeza dos textos.
3. Divisão do conteúdo em chunks com sobreposição.
4. Geração de embeddings utilizando SentenceTransformers.
5. Criação de um índice vetorial com FAISS.
6. Recebimento das perguntas do usuário pelo terminal.
7. Busca dos trechos semanticamente mais próximos da pergunta.
8. Recuperação do histórico recente da conversa.
9. Envio da pergunta, contexto e histórico ao modelo de linguagem.
10. Geração e apresentação da resposta ao usuário.

O sistema permite consultar múltiplos documentos PDF durante uma mesma sessão.

## Funcionalidades

- Chat interativo com documentos PDF.
- Processamento de múltiplos arquivos PDF.
- Extração e limpeza automática de textos.
- Divisão de documentos em chunks com overlap.
- Geração de embeddings semânticos.
- Busca vetorial utilizando FAISS.
- Recuperação dos cinco trechos mais próximos da pergunta, quando disponíveis.
- Integração com LLM através da API Groq.
- Histórico das últimas cinco interações.
- Respostas contextualizadas a partir dos documentos.
- Identificação da página e do arquivo de origem durante o processamento.
- Interface de interação via terminal.

## Tecnologias Utilizadas

| Tecnologia | Finalidade |
|------------|------------|
| Python | Linguagem principal |
| PyPDF | Extração de texto dos documentos |
| SentenceTransformers | Geração de embeddings |
| all-MiniLM-L6-v2 | Modelo de embeddings semânticos |
| FAISS | Indexação e busca vetorial |
| NumPy | Manipulação dos vetores |
| Groq API | Execução do modelo de linguagem |
| LLaMA 3.3 70B | Modelo LLM configurado no código |
| python-dotenv | Gerenciamento de variáveis de ambiente |

A implementação do pipeline RAG utiliza diretamente as bibliotecas de embeddings, busca vetorial e integração com LLM, sem depender de frameworks de orquestração.

## Arquitetura do Projeto

O sistema foi desenvolvido de forma modular, separando as principais responsabilidades.

```text
Chat-com-Documentos-usando-RAG-FAISS-e-LLM/
│
├── app.py
├── pdf_loader.py
├── rag.py
├── llm.py
├── memory.py
├── .env
├── documentos/
│   └── arquivo.pdf
└── README.md
```

### Responsabilidades dos módulos

**app.py**

Responsável pela execução principal da aplicação, carregamento dos documentos, inicialização do índice FAISS e interação com o usuário.

**pdf_loader.py**

Realiza a leitura dos arquivos PDF, limpeza do texto e divisão em chunks, preservando informações sobre a página e o arquivo de origem.

**rag.py**

Implementa a geração dos embeddings, criação do índice vetorial FAISS e recuperação dos trechos semanticamente mais próximos da pergunta.

**llm.py**

Responsável pela integração com a API Groq e construção do prompt contendo a pergunta, o contexto recuperado e o histórico da conversa.

**memory.py**

Gerencia o histórico da conversa em memória, disponibilizando as últimas cinco interações para contextualização das respostas.

**documentos/**

Diretório utilizado para armazenar os arquivos PDF que serão processados.

## Como Executar

### 1. Pré-requisitos

- Python 3.12.
- Acesso à internet para utilizar a API Groq.
- Chave de API Groq.
- Documentos PDF contendo texto extraível.

### 2. Clonar o repositório

```bash
git clone https://github.com/jrm0316/Chat-com-Documentos-usando-RAG-FAISS-e-LLM.git
```

Acesse a pasta do projeto:

```bash
cd Chat-com-Documentos-usando-RAG-FAISS-e-LLM
```

### 3. Criar o ambiente virtual

No Windows, utilizando PowerShell:

```powershell
py -3.12 -m venv .venv
```

Ative o ambiente:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```powershell
python -m pip install pypdf faiss-cpu sentence-transformers numpy groq python-dotenv
```

Na primeira execução, o SentenceTransformers poderá baixar automaticamente o modelo de embeddings.

### 5. Configurar a API Groq

Crie um arquivo `.env` na raiz do projeto e adicione:

```env
GROQ_API_KEY=sua_chave_aqui
```

A chave pode ser obtida na plataforma Groq.

**Importante:** não publique o arquivo `.env` contendo sua chave de API no GitHub.

### 6. Adicionar documentos

Crie a pasta `documentos/`, caso ainda não exista, e coloque nela os arquivos PDF que deseja consultar.

Exemplo:

```text
documentos/
├── curriculo.pdf
├── relatorio.pdf
└── material_tecnico.pdf
```

### 7. Executar a aplicação

Com o ambiente virtual ativado:

```powershell
python app.py
```

O programa realizará o carregamento dos documentos, a geração dos embeddings e a criação do índice FAISS.

Após a inicialização, será apresentada a interface de chat no terminal.

Para encerrar, digite:

```text
sair
```

## Exemplos de Utilização

O sistema permite realizar perguntas sobre as informações presentes nos documentos.

Exemplos:

```text
Você: Quais são as minhas experiências profissionais?

Você: Em qual instituição trabalhei como Analista de Sistemas?

Você: Quais tecnologias utilizei nessa experiência?

Você: Quais projetos de inteligência artificial estão mencionados?
```

O modelo utiliza os trechos recuperados dos documentos e o histórico recente para elaborar as respostas.

## Testes Realizados

Durante a validação funcional, o sistema foi executado com um currículo em PDF.

Foram realizados os seguintes testes:

| Teste | Resultado |
|-------|-----------|
| Carregamento e processamento do PDF | Aprovado |
| Geração de embeddings e criação do índice FAISS | Aprovado |
| Recuperação de experiências profissionais | Aprovado |
| Consulta de responsabilidades específicas | Aprovado |
| Pergunta contextual sobre uma experiência anterior | Resposta coerente |
| Pergunta sobre informação inexistente no documento | Resposta adequada |
| Recuperação de projetos de Inteligência Artificial | Aprovado |

Os testes demonstraram o funcionamento inicial do pipeline RAG e da integração com o modelo de linguagem.

A fidelidade integral das respostas ao documento original ainda não foi avaliada por meio de testes automatizados.

## Características Técnicas

### Processamento de documentos

O sistema utiliza PyPDF para extração de texto e divide o conteúdo em chunks de até 800 palavras, com sobreposição de 150 palavras.

### Busca semântica

Os embeddings são gerados com o modelo `all-MiniLM-L6-v2` e armazenados em um índice FAISS do tipo `IndexFlatL2`.

### Geração de respostas

As perguntas são enviadas ao modelo de linguagem juntamente com o contexto recuperado e o histórico da conversa.

### Memória

O histórico é armazenado temporariamente em memória durante a execução, utilizando as últimas cinco interações.

## Limitações Atuais

- A interface de interação é realizada pelo terminal.
- O índice FAISS é recriado a cada inicialização.
- O histórico da conversa não possui persistência.
- PDFs digitalizados como imagens podem exigir OCR.
- Chunks extensos podem sofrer truncamento durante a geração dos embeddings.
- A busca precisa tratar adequadamente situações em que existem menos chunks do que resultados solicitados.
- O sistema ainda não possui avaliação automatizada da qualidade das respostas.
- O uso da API Groq depende da disponibilidade do modelo configurado e dos limites da conta.

## Possíveis Evoluções

- Persistência do índice vetorial.
- Armazenamento permanente do histórico.
- Interface web com FastAPI ou Streamlit.
- Exibição das fontes utilizadas nas respostas.
- Melhoria da estratégia de chunking.
- Normalização dos embeddings e avaliação de métricas de similaridade.
- Testes automatizados de recuperação e geração.
- Suporte a documentos digitalizados com OCR.
- Gerenciamento de documentos sem necessidade de reconstruir todo o índice.

Essas funcionalidades representam possibilidades de evolução e não fazem parte da implementação atual.

## Possíveis Aplicações

- Assistentes corporativos para consulta de documentos.
- Análise de relatórios e materiais técnicos.
- Sistemas de perguntas e respostas sobre bases documentais.
- Assistentes educacionais.
- Consulta de manuais e documentação interna.
- Exploração de informações em arquivos PDF.

## Conclusão

Este projeto demonstra a implementação prática de um sistema RAG utilizando Python, SentenceTransformers, FAISS e modelos de linguagem executados através da Groq.

A aplicação reúne conceitos de processamento de documentos, embeddings, busca semântica, engenharia de prompts e memória de conversação.

O desenvolvimento contribui para o estudo e a aplicação de técnicas utilizadas em sistemas de Inteligência Artificial voltados à recuperação de informações e à construção de assistentes baseados em documentos.
