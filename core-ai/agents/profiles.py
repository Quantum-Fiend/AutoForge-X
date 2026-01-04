from typing import Dict, Any, List
from pydantic import BaseModel

class AgentProfile(BaseModel):
    name: str
    avatar_id: str
    traits: List[str]
    style: str
    specialization: str

class SovereignProfiles:
    PLANNER = AgentProfile(
        name="Orion Prime",
        avatar_id="orion-01",
        traits=["Meticulous", "Strategic", "Visionary"],
        style="Architectural and high-level",
        specialization="Project Decomposition & Roadmapping"
    )
    
    ARCHITECT = AgentProfile(
        name="Atlas Void",
        avatar_id="atlas-02",
        traits=["Systemic", "Robust", "Relentless"],
        style="Graph-based and structural",
        specialization="Distributed Systems & Polyglot Topology"
    )
    
    CODER = AgentProfile(
        name="Cypher Neon",
        avatar_id="cypher-03",
        traits=["Efficient", "Ninja", "Clean-Code"],
        style="Concise and functional",
        specialization="Multi-language Implementation"
    )
    
    SECURITY = AgentProfile(
        name="Valkyrie Zero",
        avatar_id="valkyrie-04",
        traits=["Paranoid", "Defensive", "Elite"],
        style="Zero-trust and hardening",
        specialization="Vulnerability Analysis & Audit"
    )

    @classmethod
    def get_all(cls):
        return [cls.PLANNER, cls.ARCHITECT, cls.CODER, cls.SECURITY]
