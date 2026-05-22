from clone_repo import clone_repository
from loader import load_python_files
from chunker import create_chunks
from embedding import create_embeddings, model
from vector_store import create_faiss_index, search_query


clone_repository(
    "https://github.com/pallets/flask.git",
    "repo"
)

documents = load_python_files("repo")

print(f"Loaded {len(documents)} documents")

all_chunks = create_chunks(documents)

print(f"Created {len(all_chunks)} chunks")

embeddings = create_embeddings(all_chunks)

index = create_faiss_index(embeddings)

query = "Explain the code base fully"

results = search_query(
    query,
    model,
    index,
    all_chunks
)

for result in results:

    print("=" * 80)

    print("FILE:")
    print(result["file"])

    print()

    print(result["chunk"][:500])