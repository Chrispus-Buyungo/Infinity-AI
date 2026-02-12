from llm.client import call_llm
from tools.router import route
from config import PERSONALITY


def execute_step(goal, step, memory):
    """
    Executes a single step from the planner.
    Detects structured tags and routes accordingly.
    """

    tag, clean_step = extract_tag(step)

    # ---------------------------------------
    # 1. Try tool routing first
    # ---------------------------------------
    tool_result = route(tag, clean_step)

    if tool_result:
        return tool_result

    # ---------------------------------------
    # 2. If no tool matched, use LLM fallback
    # ---------------------------------------
    messages = [
        {
            "role": "system",
            "content": f"{PERSONALITY}\nYou are executing a structured plan step."
        },
        {
            "role": "user",
            "content": (
                f"Goal: {goal}\n"
                f"Step Type: {tag}\n"
                f"Step Instruction: {clean_step}\n"
                f"Relevant Context: {memory.get_short_context()}"
            )
        }
    ]

    return call_llm(messages)


# -------------------------------------------
# Helper: Extract Structured Tag
# -------------------------------------------

def extract_tag(step):
    """
    Extracts tag like [RESEARCH] from step.
    Returns (tag, clean_step)
    """

    step = step.strip()

    if step.startswith("[") and "]" in step:
        tag = step.split("]")[0] + "]"
        clean_step = step[len(tag):].strip()
        return tag, clean_step

    return None, step