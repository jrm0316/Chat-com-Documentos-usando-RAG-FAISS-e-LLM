# Chat-com-Documentos-usando-RAG-FAISS-e-LLM
Este projeto implementa um sistema de chat inteligente capaz de interagir com documentos PDF utilizando Inteligência Artificial. A aplicação permite que o usuário faça perguntas em linguagem natural e receba respostas baseadas no conteúdo dos arquivos carregados.


Objetivo   
Demonstrar, na prática, como integrar modelos de linguagem (LLMs) a fluxos de backend utilizando a técnica de RAG (Retrieval-Augmented Generation), criando um sistema capaz de buscar, interpretar e responder com base em dados reais.


Como Funciona     
O sistema segue um fluxo estruturado:   
    1. Leitura de múltiplos arquivos PDF   
    2. Extração e divisão do texto em partes (chunks)  
    3. Geração de embeddings semânticos  
    4. Indexação com FAISS para busca eficiente  
    5. Recebimento da pergunta do usuário  
    6. Recuperação dos trechos mais relevantes  
    7. Envio do contexto + pergunta para o LLM  
    8. Geração da resposta baseada nos documentos  


Funcionalidades       
    * Chat interativo com documentos PDF  
    * Suporte a múltiplos arquivos simultaneamente  
    * Busca semântica eficiente com FAISS   
    * Geração de respostas com LLM (Groq)   
    * Memória de contexto entre interações   
    * Respostas baseadas em conteúdo real (redução de alucinações)  


Tecnologias Utilizadas       
    * Python   
    * LangChain   
    * FAISS  
    * Sentence Transformers  
    * Groq (LLM - LLaMA 3)  
    * Prompt Engineering  
    * Manipulação de arquivos (PDF)  


Arquitetura do Projeto            
O sistema foi estruturado de forma modular:  
    * app.py → Orquestra o fluxo principal e interação com o usuário  
    * pdf_loader.py → Responsável pela leitura e processamento dos PDFs  
    * memory.py → Gerenciamento do histórico de conversa  
    * llm.py → Integração com o modelo de linguagem (Groq)  
    * documentos/ → Base de conhecimento (arquivos PDF)  
 

Diferenciais               
    * Implementação completa de RAG aplicada a documentos reais  
    * Uso de busca vetorial (FAISS) para recuperação eficiente  
    * Sistema com memória de contexto (simulação de chat real)  
    * Arquitetura modular e escalável  
    * Aplicação prática de IA em backend  


Possíveis Aplicações          
    * Assistentes corporativos internos  
    * Análise de documentos e relatórios  
    * Sistemas de suporte e FAQ inteligente  
    * Leitura automatizada de contratos e materiais técnicos  
    * Bases de conhecimento com IA  


Como Executar (Resumo)         
    1. Clonar o repositório  
    2. Instalar dependências  
    3. Configurar variável de ambiente (GROQ_API_KEY)  
    4. Adicionar arquivos PDF na pasta documentos/  
    5. Executar o sistema e iniciar o chat  

Resumo Final       
Este projeto demonstra a construção de um sistema completo de IA aplicado a documentos, integrando RAG, busca vetorial e LLMs para criação de um chat inteligente com memória de contexto, simulando aplicações reais utilizadas em ambientes corporativos.
