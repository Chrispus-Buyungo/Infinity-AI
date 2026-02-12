from llm.client import call_llm
from config import PERSONALITY


def create_plan(goal, memory_context=None):
    """
    Generates a structured tool-aware execution plan.
    Each step must include an action tag.
    """

    system_prompt = f"""
{PERSONALITY}

You are an advanced autonomous planning engine.

Rules:
- Break the goal into logical numbered steps.
- Each step MUST start with one of these tags:

[RESEARCH]
[ANALYZE]
[DESIGN]
[CALCULATE]
[WRITE]
[BUILD]
[DECIDE]

- Each step must be actionable.
- No explanations.
- Only a numbered list.
- Maximum 8 steps.
"""

    user_prompt = f"""
Goal:
{goal}

Create the best structured execution plan.
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    return call_llm(messages, memory_context=memory_context)