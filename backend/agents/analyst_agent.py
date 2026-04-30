from core.llm import call_llm

def analyze(q, data):
    prompt = f"Analyze data {data} for question {q}"
    return call_llm(prompt)
