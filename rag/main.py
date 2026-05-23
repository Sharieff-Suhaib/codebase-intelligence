from clone_repo import clone_repository
from loader import load_python_files
from chunker import extract_code_chunks
from embedding import create_embeddings, model
from vector_store import create_faiss_index, search_query, build_prompt
from generate import generate_response

clone_repository(
    "https://github.com/pallets/flask.git",
    "repo"
)

documents = load_python_files("repo")

# print(f"Loaded {len(documents)} documents")

all_chunks = extract_code_chunks(documents)

# print(f"Created {len(all_chunks)} chunks")

embeddings = create_embeddings(all_chunks)

index = create_faiss_index(embeddings)

query = "Explain the code of teardown_request"

results = search_query(
    query,
    model,
    index,
    all_chunks
)

prompt = build_prompt(
    query,
    results
)

answer = generate_response(prompt)
print("AI response\n")
print(answer)


