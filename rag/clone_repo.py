import git
import os

def clone_repository(repo_url, repo_folder="repo"):

    if not os.path.exists(repo_folder):
        git.Repo.clone_from(repo_url, repo_folder)
        print("Repository cloned.")
    else:
        print("Repository already exists.")