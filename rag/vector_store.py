import faiss
import numpy as np


def create_faiss_index(embeddings):
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))
    return index


def search_query(query, model, index, all_chunks, k=5):

    query_vec = model.encode([query])

    D, I = index.search(np.array(query_vec), k=k)

    results = []
    context = ""
    for idx in I[0]:
        context += all_chunks[idx]["chunk"]
        context += "\n\n"
        results.append({
            "file": all_chunks[idx]["file"],
            "chunk": all_chunks[idx]["chunk"]
        })

    return context