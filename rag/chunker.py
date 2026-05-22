def chunk_text(text,chunk_size=500):
  chunks = []

  for i in range(0,len(text),chunk_size):
    chunks.append(text[i:i+chunk_size])
  return chunks

def create_chunks(documents):
  all_chunks = []

  for doc in documents:
    chunks = chunk_text(doc["content"])
    
    for chunk in chunks:
      all_chunks.append({
          "file" : doc["file"],
          "chunk" : chunk
      })
  # print(len(all_chunks))
  return all_chunks;