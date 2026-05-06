from rag.retriever import retrieve
import requests

def answer(query):
    context = retrieve(query)

    analysis = requests.get("http://model-api:8000/analyze").json()

    return {
        "query": query,
        "context": context,
        "analysis": analysis,
        "answer": f"""
Root Cause: {analysis['root_cause']}

Context:
{context}

Explanation:
Likely cascading failure detected in dependency graph.
"""
    }