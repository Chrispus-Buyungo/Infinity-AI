import json
import os


class Memory:
    def __init__(self):
        self.memory_file = "memory_store.json"
        self.short_term = []
        self.long_term = []

    # ----------------------------------------
    # Load memory from file
    # ----------------------------------------
    def load(self):
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, "r") as f:
                    data = json.load(f)

                    self.short_term = data.get("short_term", [])
                    self.long_term = data.get("long_term", [])

            except Exception:
                # If file is corrupted
                self.short_term = []
                self.long_term = []
        else:
            self.short_term = []
            self.long_term = []

    # ----------------------------------------
    # Save ALL memory to file
    # ----------------------------------------
    def persist(self):
        data = {
            "short_term": self.short_term,
            "long_term": self.long_term
        }

        with open(self.memory_file, "w") as f:
            json.dump(data, f, indent=2)

    # ----------------------------------------
    # Add interaction to short-term memory
    # ----------------------------------------
    def add_interaction(self, role, content):
        self.short_term.append({
            "role": role,
            "content": content
        })

        # Prevent short-term memory from growing forever
        if len(self.short_term) > 20:
            self.short_term = self.short_term[-20:]

    # ----------------------------------------
    # Get recent short-term context
    # ----------------------------------------
    def get_short_context(self, limit=6):
        return self.short_term[-limit:]

    # ----------------------------------------
    # Save summarized data into long-term memory
    # ----------------------------------------
    def save_long_term(self, data):
        self.long_term.append(data)

        # Keep long-term memory manageable
        if len(self.long_term) > 100:
            self.long_term = self.long_term[-100:]

    # ----------------------------------------
    # Improved relevance search
    # ----------------------------------------
    def get_relevant_memory(self, goal):
        if not goal:
            return []

        goal_words = set(goal.lower().split())
        scored_memories = []

        for item in self.long_term:
            text = json.dumps(item).lower()
            text_words = set(text.split())

            # Score by word overlap
            score = len(goal_words.intersection(text_words))

            if score > 0:
                scored_memories.append((score, item))

        # Sort by highest relevance
        scored_memories.sort(key=lambda x: x[0], reverse=True)

        # Return top 5 relevant memories
        return [item for _, item in scored_memories[:5]]

    # ----------------------------------------
    # Clear memory manually
    # ----------------------------------------
    def clear_short_term(self):
        self.short_term = []

    def clear_all(self):
        self.short_term = []
        self.long_term = []
        self.persist()