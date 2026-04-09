from pdf_loader import carregar_pdf
from rag import gerar_embeddings, criar_indice, buscar
from llm import responder
from memory import adicionar_interacao, obter_historico
import os

pasta = "documentos"
textos = []

print("\n📄 Carregando documentos...\n")

for arquivo in os.listdir(pasta):
    if arquivo.endswith(".pdf"):
        caminho = os.path.join(pasta, arquivo)
        print(f"Carregando: {arquivo}")
        textos.extend(carregar_pdf(caminho))

print(f"\nTotal de chunks carregados: {len(textos)}")

textos_str = [t["texto"] for t in textos]

print("⚙️ Gerando embeddings...")
embeddings = gerar_embeddings(textos_str)

print("📦 Criando índice FAISS...")
index = criar_indice(embeddings)

print("\n💬 Chat iniciado! (digite 'sair' para encerrar)\n")

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    resultados = buscar(pergunta, textos, index)

    contexto = "\n".join([
        f"[{r.get('arquivo', 'doc')} - Página {r['pagina']}] {r['texto']}"
        for r in resultados
    ])

    historico = obter_historico()

    resposta = responder(pergunta, contexto, historico)

    print("\nIA:", resposta, "\n")

    adicionar_interacao(pergunta, resposta)