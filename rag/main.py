import git
import os
git.Repo.clone_from(
    "https://github.com/pallets/flask.git","repo"
)

documents = []

for root,dir,files in os.walk("repo"):
  for file in files:
    if file.endswith(".py"):
      path = os.path.join(root,file)

      try:
        with open(path,"r",encoding="utf-8") as f:
          text = f.read()

          documents.append({
              "file" : path,
              "content" : text
          })
      except:
        pass
print(len(documents))



def chunk_text(text,chunk_size=500):
  chunks = []

  for i in range(0,len(text),chunk_size):
    chunks.append(text[i:i+chunk_size])
  return chunks


all_chunks = []

for doc in documents:
  chunks = chunk_text(doc["content"])
  
  for chunk in chunks:
    all_chunks.append({
        "file" : doc["file"],
        "chunk" : chunk
    })
print(len(all_chunks))



from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [chunk["chunk"] for chunk in all_chunks]
embeddings = model.encode(texts)
# print(embeddings[0])



import faiss
import numpy as np
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

query = """Explain the code base fully"""
query_vec = model.encode([query])
D,I = index.search(np.array(query_vec), k=5)



for idx in I[0]:

    print("=" * 80)

    print("FILE:")
    print(all_chunks[idx]["file"])

    print()

    print(all_chunks[idx]["chunk"][:500])