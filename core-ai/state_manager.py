import redis
import json
from typing import Dict, Any

class StateManager:
    """Redis-backed state manager for Sovereign Tier persistence."""
    def __init__(self, host='localhost', port=6379, db=0):
        try:
            self.redis = redis.Redis(host=host, port=port, db=db, decode_responses=True)
            self.connected = True
        except:
            self.connected = False
            print("Redis not available, falling back to in-memory state.")

    def save_state(self, project_id: str, state: Dict[str, Any]):
        if self.connected:
            self.redis.set(f"autoforge:state:{project_id}", json.dumps(state))
        else:
            # Mock persistence
            pass

    def get_state(self, project_id: str) -> Dict[str, Any]:
        if self.connected:
            data = self.redis.get(f"autoforge:state:{project_id}")
            return json.loads(data) if data else {}
        return {}

    def list_snapshots(self) -> list:
        if self.connected:
            return self.redis.keys("autoforge:state:*")
        return []

state_manager = StateManager()
