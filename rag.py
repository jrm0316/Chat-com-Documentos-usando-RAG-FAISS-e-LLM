import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def gerar_embeddings(textos):
    return model.encode(textos)

def criar_indice(embeddings):
    embeddings = np.array(embeddings).astype("float32")
    dim = embeddings.shape[1]

    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    return index

def buscar(query, textos, index, k=5):
    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    distancias, indices = index.search(query_embedding, k)

    resultados = []

    for i, idx in enumerate(indices[0]):
        resultados.append(textos[idx])

    return resultados