from typing import List, Dict, Any
import datetime

class CerebrumMemory:
    """A simulated vector memory system for long-term project awareness."""
    def __init__(self):
        self.memory_store = []

    def store_decision(self, agent: str, decision: str, context: str):
        self.memory_store.append({
            "timestamp": datetime.datetime.now().isoformat(),
            "agent": agent,
            "decision": decision,
            "context": context
        })

    def query_context(self, query: str) -> List[Dict[str, Any]]:
        # Mocking a vector search return
        return [m for m in self.memory_store if query.lower() in m["context"].lower()][:5]

    def get_project_history(self) -> str:
        history = ""
        for m in self.memory_store:
            history += f"[{m['timestamp']}] {m['agent']}: {m['decision']}\n"
        return history

cerebrum = CerebrumMemory()
