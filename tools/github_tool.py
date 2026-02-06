import requests

def search_github(keyword: str):
    url = "https://api.github.com/search/repositories"
    params = {
        "q": keyword,
        "sort": "stars",
        "order": "desc"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        repos = response.json().get("items", [])[:3]

        results = []
        for repo in repos:
            results.append({
                "name": repo["name"],
                "stars": repo["stargazers_count"],
                "description": repo["description"],
                "url": repo["html_url"]
            })
        return results

    except requests.exceptions.RequestException as e:
        return {"error": f"GitHub API unreachable: {str(e)}"}
