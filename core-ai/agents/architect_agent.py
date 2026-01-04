from typing import Dict, Any, List
from pydantic import BaseModel
from .definitions import AgentBase, ProjectSpec
from .cerebrum import cerebrum

class ArchitectAgent(AgentBase):
    def __init__(self):
        super().__init__(
            name="Atlas",
            role="System Architect",
            goal="Design high-fidelity architectural maps and system structures.",
            backstory="A visionary architect who sees systems as living organisms, specializing in microservices and distributed graphs."
        )

    def design(self, spec: ProjectSpec) -> Dict[str, Any]:
        """Generates a detailed design and a Mermaid diagram."""
        mermaid_diagram = self._generate_mermaid(spec)
        
        design_output = {
            "file_structure": self._recommend_structure(spec),
            "mermaid_diagram": mermaid_diagram,
            "tech_stack": spec.tech_stack,
            "architecture_pattern": spec.architecture_pattern,
            "complexity_score": 0.88
        }
        
        cerebrum.store_decision(
            self.name, 
            f"Finalized architecture for {spec.name}", 
            f"Used {spec.architecture_pattern} with {', '.join(spec.tech_stack)}"
        )
        
        return design_output

    def _generate_mermaid(self, spec: ProjectSpec) -> str:
        return f"""
graph TD
    User((User)) --> API[FastAPI Gateway]
    API --> ServiceA[{spec.name} Core]
    ServiceA --> DB[(PostgreSQL)]
    ServiceA --> Cache[(Redis)]
    ServiceA --> Cloud[Cloud Storage]
"""

    def _recommend_structure(self, spec: ProjectSpec) -> List[str]:
        return ["app/", "app/api/", "app/core/", "app/models/", "tests/", "docs/", "Dockerfile", "README.md"]
