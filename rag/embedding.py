from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(all_chunks):

    texts = [chunk["chunk"] for chunk in all_chunks]
    embeddings = model.encode(texts)
    # print(embeddings[0])
    return embeddings