from fastapi import FastAPI
from llm.copilot_engine import answer

app = FastAPI()

@app.get("/ask")
def ask(q: str):
    return answer(q)