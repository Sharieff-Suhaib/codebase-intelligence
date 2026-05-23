import faiss
import numpy as np

def create_faiss_index(embeddings):
    embeddings = np.array(
        embeddings,
        dtype=np.float32
    )
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    return index


def search_query(
    query,
    model,
    index,
    all_chunks,
    k=2
):
    query_vec = model.encode([query])
    query_vec = np.array(
        query_vec,
        dtype=np.float32
    )
    distances, indices = index.search(
        query_vec,
        k=k
    )
    results = []

    for rank, idx in enumerate(indices[0]):
        chunk_data = all_chunks[idx]
        similarity_score = distances[0][rank]

        results.append({
            "file": chunk_data["file"],
            "type": chunk_data["type"],
            "name": chunk_data["name"],
            "chunk": chunk_data["chunk"],
            "score": float(similarity_score)
        })

        # print(f"\nResult #{rank + 1}")
        # print(f"File: {chunk_data['file']}")
        # print(f"Type: {chunk_data['type']}")
        # print(f"Name: {chunk_data['name']}")
        # print(f"Distance Score: {similarity_score}")
        # print("-" * 80)
    return results


def build_prompt(query, results):

    context = ""

    for result in results:

        context += f"""
        FILE: {result['file']}
        TYPE: {result['type']}
        NAME: {result['name']}

        CODE:
        {result['chunk']}

        ==================================
        """

    prompt = f"""
        You are an AI codebase assistant.

        Answer the question using ONLY the repository context below.

        Question:
        {query}

        Repository Context:
        {context}
        Only explain the actual implementation.
        Ignore tests and examples.
    """

    return prompt