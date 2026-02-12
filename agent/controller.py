from agent.planner import create_plan
from agent.executor import execute_step
from agent.reflector import reflect
from agent.memory import Memory
from llm.client import call_llm
from config import MAX_STEPS
from utils.console import typewriter
from tools.math_ai import MathAI


# =================================================
# INITIALIZE TOOLS
# =================================================

math_tool = MathAI()


# =================================================
# MAIN AGENT LOOP
# =================================================

def run_agent(goal):
    memory = Memory()
    memory.load()

    # Store user input immediately
    memory.add_interaction("user", goal)

    short_context = memory.get_short_context(limit=10)
    relevant_memory = memory.get_relevant_memory(goal)

    if is_simple_query(goal):
        return handle_direct_mode(goal, memory, short_context, relevant_memory)

    return handle_planning_mode(goal, memory, short_context, relevant_memory)


# =================================================
# DIRECT MODE
# =================================================

def handle_direct_mode(goal, memory, short_context, relevant_memory):

    print("⚡ Direct Response Mode\n")

    # =====================================
    # 🔢 MATH TOOL ROUTING
    # =====================================

    if math_tool.is_math_query(goal):

        parts = goal.split(maxsplit=2)

        command = parts[0]
        show_steps = False

        # Handle step mode
        if len(parts) > 1 and parts[1].lower() == "steps":
            if len(parts) < 3:
                response = "Please provide an expression after 'steps'."
            else:
                show_steps = True
                expression = parts[2]
                response = math_tool.calculate(command, expression, show_steps)
        else:
            if len(parts) < 2:
                response = "Invalid math command format."
            else:
                expression = goal[len(command):].strip()
                response = math_tool.calculate(command, expression, show_steps)

        memory.add_interaction("assistant", response)
        memory.persist()
        return response

    # =====================================
    # OTHERWISE → SEND TO LLM
    # =====================================

    messages = []

    messages.append({
        "role": "system",
        "content": "You are NOVA, a personal AI assistant with memory."
    })

    if relevant_memory:
        messages.append({
            "role": "system",
            "content": f"Relevant long-term memory:\n{relevant_memory}"
        })

    messages.extend(short_context)

    response = call_llm(messages)

    memory.add_interaction("assistant", response)
    memory.persist()

    return response


# =================================================
# PLANNING MODE
# =================================================

def handle_planning_mode(goal, memory, short_context, relevant_memory):

    print("Planning...\n")

    plan_text = create_plan(goal)
    typewriter(plan_text)

    steps = [s.strip() for s in plan_text.split("\n") if s.strip()]

    for step_number, step in enumerate(steps[:MAX_STEPS], start=1):

        typewriter(f"\nStep {step_number}: {step}", fast=True)

        result = execute_step(goal, step, memory)

        memory.add_interaction("assistant", f"[Executed Step {step_number}] {step}")
        memory.add_interaction("assistant", result)

        typewriter("Result:")
        typewriter(result, fast=True)

    print("\nReflecting...\n")

    reflection = reflect(goal, memory.get_short_context(limit=12))

    memory.save_long_term({
        "goal": goal,
        "summary": reflection
    })

    memory.add_interaction("assistant", reflection)
    memory.persist()

    print("\nFinal Output:\n")
    typewriter(reflection)

    return reflection


# =================================================
# SMART QUERY CLASSIFIER
# =================================================

def is_simple_query(goal):

    goal_lower = goal.lower().strip()

    if goal_lower in ["continue", "go on", "ya lets continue"]:
        return True

    simple_starters = [
        "hi",
        "hello",
        "what",
        "who",
        "when",
        "where",
        "why",
        "how",
        "tell me",
        "explain"
    ]

    if any(goal_lower.startswith(word) for word in simple_starters):
        return True

    if len(goal.split()) > 18:
        return False

    return True