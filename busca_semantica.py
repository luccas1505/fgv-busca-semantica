import json
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# carregar dados limpos
with open('dados/noticias_limpas.json', 'r', encoding='utf-8') as f:
    noticias = json.load(f)


# modelo de embeddings
modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')


# extrair textos
textos = [n['texto'] for n in noticias]

# gerar embeddings
embeddings = modelo.encode(textos)


def buscar(query, top_k=3):

    query_emb = modelo.encode([query])

    sims = cosine_similarity(query_emb, embeddings)[0]

    # ordenar mais relevantes
    indices = sims.argsort()[::-1][:top_k]

    resultados = []

    for i in indices:
        resultados.append({
            "titulo": noticias[i]["titulo"],
            "score": float(sims[i]),
            "data": noticias[i]["data"]
        })

    return resultados


# teste rápido
if __name__ == "__main__":

    while True:
        query = input("\nDigite sua busca (ou ENTER pra sair): ")

        if not query:
            break

        resultados = buscar(query)

        for r in resultados:
            print("\n---")
            print(r["titulo"])
            print("score:", round(r["score"], 3))
            print("data:", r["data"])