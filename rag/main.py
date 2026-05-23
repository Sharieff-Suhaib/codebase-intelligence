from clone_repo import clone_repository
from loader import load_code_files
from chunker import create_chunks
from embedding import create_embeddings, model
from vector_store import create_faiss_index, search_query, build_prompt
from generate import generate_response

clone_repository(
    "https://github.com/hiteshchoudhary/js-hindi-youtube.git",
    "repo"
)

documents = load_code_files("repo")


all_chunks = create_chunks(documents)


embeddings = create_embeddings(all_chunks)

index = create_faiss_index(embeddings)

query = "Explain the promises.js file in this repo in one line"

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


