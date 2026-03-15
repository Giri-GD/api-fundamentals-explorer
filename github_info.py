import requests

def get_repos(username):

    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url)

    if response.status_code != 200:
        return []

    repos = response.json()

    repo_list = []

    for repo in repos:

        repo_list.append({
            "Repository": repo["name"],
            "Stars": repo["stargazers_count"],
            "Language": repo["language"],
            "Updated": repo["updated_at"]
        })

    return repo_list
