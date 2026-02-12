from agent.controller import run_agent
import time
import sys
import random


# --------------------------------------
# Typewriter Effect
# --------------------------------------
def typewriter(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()

        # Natural human typing feel
        if char in ".!?":
            time.sleep(0.3)
        else:
            time.sleep(random.uniform(0.01, 0.03))

    print()  # Move to next line


# --------------------------------------
# MAIN PROGRAM
# --------------------------------------
if __name__ == "__main__":
    print("NOVA Personal AI Agent")
    print("----------------------")

    while True:
        goal = input("\nUser: ")

        if goal.lower() == "exit":
            break

        result = run_agent(goal)

        print("\nNova:\n")
        typewriter(result)