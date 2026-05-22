import os
def load_python_files(repo_folder="repo"):
  documents = []

  for root,dir,files in os.walk(repo_folder):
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
  return documents
