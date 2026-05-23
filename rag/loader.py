import os
def load_code_files(repo_folder="repo"):
  documents = []
  SUPPORTED_EXTENSIONS = {
      ".py": "python",
      ".js": "javascript",
      ".ts": "typescript",
      ".java": "java",
      ".cpp": "c++",
      ".c": "c",
      ".go": "go",
      ".rs": "rust"
  }
  ignored_dirs = {
        "tests",
        "__pycache__",
        "venv",
        ".git",
        "node_modules",
        "dist",
        "build"
  }
  for root,dirs,files in os.walk(repo_folder):
    dirs[:] = [
        d for d in dirs
        if d.lower() not in ignored_dirs
    ]
    for file in files:
        path = os.path.join(root,file)
        extension = os.path.splitext(file)[1]
        if extension not in SUPPORTED_EXTENSIONS: continue

        try:
          with open(path,"r",encoding="utf-8") as f:
            text = f.read()
            if len(text.strip()) == 0:
              continue
            documents.append({
                "file" : path,
                "language": SUPPORTED_EXTENSIONS[extension],
                "content" : text
            })
        except:
          pass
  # print(len(documents))
  return documents
