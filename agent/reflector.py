from llm.client import call_llm

def reflect(goal, memory_context):
    messages = [
        {"role": "system", "content":
         "Analyze progress and determine if goal is achieved or needs adjustment."},
        {"role": "user",
         "content": f"Goal: {goal}\nProgress:\n{memory_context}"}
    ]

    return call_llm(messages)