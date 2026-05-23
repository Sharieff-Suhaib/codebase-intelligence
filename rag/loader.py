import os
def load_python_files(repo_folder="repo"):
  documents = []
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
        if (
            file.endswith(".py") and "test" not in file.lower()
        ):
          try:
            with open(path,"r",encoding="utf-8") as f:
              text = f.read()

              documents.append({
                  "file" : path,
                  "content" : text
              })
          except:
            pass
  # print(len(documents))
  return documents
