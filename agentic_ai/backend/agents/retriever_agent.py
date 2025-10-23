import requests

class RetrieverAgent:
    def search_papers(self, query, max_results=5):
        url = f"http://export.arxiv.org/api/query?search_query=all:{query}&max_results={max_results}"
        response = requests.get(url)
        return response.text  # later parse XML to structured data
