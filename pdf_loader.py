from pypdf import PdfReader
import re


def limpar_texto(texto):
    # remove quebras de linha
    texto = texto.replace("\n", " ")

    # remove hifens quebrados
    texto = re.sub(r"-\s+", "", texto)

    # remove espaços duplicados
    texto = re.sub(r"\s+", " ", texto)

    return texto.strip()


def dividir_texto(texto, tamanho=800, overlap=150):
    """
    Divide o texto em chunks com sobreposição (overlap)
    ideal para RAG
    """

    palavras = texto.split()
    chunks = []

    i = 0
    while i < len(palavras):
        chunk = palavras[i:i + tamanho]
        chunk_texto = " ".join(chunk)
        chunks.append(chunk_texto)

        # avança com overlap
        i += (tamanho - overlap)

    return chunks


def carregar_pdf(caminho_pdf):
    reader = PdfReader(caminho_pdf)

    chunks = []

    for i, pagina in enumerate(reader.pages):
        texto = pagina.extract_text()

        if texto:
            texto = limpar_texto(texto)

            partes = dividir_texto(texto)

            for parte in partes:
               chunks.append({
                "texto": parte,
                "pagina": i + 1,
                "arquivo": caminho_pdf
            }) 

    return chunks