import ast


def extract_code_chunks(documents):

    all_chunks = []
    for doc in documents:
        code = doc["content"]
        try:
            tree = ast.parse(code)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    function_code = ast.get_source_segment(
                        code,
                        node
                    )

                    all_chunks.append({
                        "file": doc["file"],
                        "type": "function",
                        "name": node.name,
                        "chunk": function_code
                    })
                elif isinstance(node, ast.ClassDef):
                    class_code = ast.get_source_segment(
                        code,
                        node
                    )

                    all_chunks.append({
                        "file": doc["file"],
                        "type": "class",
                        "name": node.name,
                        "chunk": class_code
                    })

        except Exception as e:
            print(f"AST parsing failed for {doc['file']}")
    return all_chunks