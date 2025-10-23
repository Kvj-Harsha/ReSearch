# main.py
from agents.planner_agent import PlannerAgent
from agents.retriever_agent import RetrieverAgent
from agents.summarizer_agent import SummarizerAgent

planner = PlannerAgent()
retriever = RetrieverAgent()
summarizer = SummarizerAgent()

def run_system(user_query):
    task = planner.plan(user_query)
    papers = retriever.search_papers(task)
    summaries = []
    for paper in papers:
        summaries.append(summarizer.summarize(paper['abstract']))
    return summaries

if __name__ == "__main__":
    query = input("Enter your research topic: ")
    results = run_system(query)
    print(results)
