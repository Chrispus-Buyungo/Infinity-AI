from tools.calculator import calculate
from tools.search import search
from tools.task_manager import save_task


def route(tag, step_text):
    """
    Routes execution to the correct tool.

    Priority:
    1. Structured tag routing
    2. Intelligent keyword fallback
    """

    text = step_text.strip().lower()

    # -------------------------------------
    # 1. TAG-BASED ROUTING (Primary Mode)
    # -------------------------------------

    if tag == "[CALCULATE]":
        return calculate(step_text)

    if tag == "[RESEARCH]":
        return search(step_text)

    if tag == "[SEARCH]":
        return search(step_text)

    if tag == "[SAVE]":
        return save_task(step_text)

    if tag == "[TASK]":
        return save_task(step_text)

    # -------------------------------------
    # 2. KEYWORD FALLBACK (Legacy Support)
    # -------------------------------------

    if "calculate" in text:
        expression = text.replace("calculate", "").strip()
        return calculate(expression)

    if "search" in text:
        query = text.replace("search", "").strip()
        return search(query)

    if "save task" in text:
        task = text.replace("save task", "").strip()
        return save_task(task)

    # -------------------------------------
    # 3. No Tool Matched
    # -------------------------------------

    return None