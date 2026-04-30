from core.llm import call_llm

def generate_sql(plan):
    prompt = f"Generate SQL for metric {plan}"
    return call_llm(prompt)
