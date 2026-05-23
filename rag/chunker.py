def chunk_text(
    text,
    chunk_size=1200,
    overlap=200
):
    chunks = []
    start = 0
    text_length = len(text)
    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def create_chunks(documents):
    all_chunks = []
    for doc in documents:
        chunks = chunk_text(
            doc["content"]
        )
        for i, chunk in enumerate(chunks):
            all_chunks.append({
                "file": doc["file"],
                "language": doc["language"],
                "chunk_id": i,
                "chunk": chunk
            })

    return all_chunks