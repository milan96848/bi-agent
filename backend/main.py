from fastapi import FastAPI
from agents.planner import plan
from agents.sql_agent import generate_sql
from agents.analyst_agent import analyze
from core.executor import run_sql

app = FastAPI()

@app.post("/query")
def query(q: dict):
    p = plan(q["question"])
    sql = generate_sql(p)
    df = run_sql(sql)
    summary = analyze(q["question"], df.to_dict())
    return {"plan":p,"sql":sql,"summary":summary}
