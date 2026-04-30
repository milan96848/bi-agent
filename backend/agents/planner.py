from core.llm import call_llm
import json

def plan(q):
    prompt = f"Extract metric and dimension from: {q} in JSON"
    try:
        return json.loads(call_llm(prompt))
    except:
        return {"metric":"gmv","dimension":"channel"}
