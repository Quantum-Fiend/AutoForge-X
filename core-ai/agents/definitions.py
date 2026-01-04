from typing import Dict, Any, List
from pydantic import BaseModel, Field
from .tools import AgentTools

class ProjectSpec(BaseModel):
    name: str
    description: str
    tech_stack: List[str]
    architecture_pattern: str

class AgentBase:
    def __init__(self, name: str, role: str, goal: str, backstory: str):
        self.name = name
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.tools = AgentTools()

class PlannerAgent(AgentBase):
    def __init__(self):
        super().__init__(
            name="Orion",
            role="Lead Project Planner",
            goal="Analyze user requirements and create a structured ProjectSpec.",
            backstory="High-level strategist who excels at translating vague ideas into technical specifications."
        )

    def plan(self, task: str) -> ProjectSpec:
        # Simulate LLM output parsing to Pydantic model
        return ProjectSpec(
            name="ProjectAlpha",
            description=f"Automated build for: {task}",
            tech_stack=["Python", "FastAPI"],
            architecture_pattern="Layered Architecture"
        )

class ArchitectAgent(AgentBase):
    def __init__(self):
        super().__init__(
            name="Atlas",
            role="System Architect",
            goal="Design a detailed file structure and API schema.",
            backstory="Experienced architect who ensures scalability and security are built-in."
        )

    def design(self, spec: ProjectSpec) -> Dict[str, Any]:
        return {
            "file_structure": ["app/", "tests/", "README.md"],
            "dependencies": spec.tech_stack,
            "complexity_score": 0.85
        }

class CoderAgent(AgentBase):
    def __init__(self):
        super().__init__(
            name="Cypher",
            role="Polyglot Coder",
            goal="Implement the architecture with clean, efficient code.",
            backstory="Ninja coder who writes bug-free code across any language stack."
        )

    def code(self, design: Dict[str, Any]) -> Dict[str, str]:
        # Implementation of code generation
        return {
            "app/main.py": "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/')\ndef root(): return {'status': 'ok'}",
            "tests/test_main.py": "def test_root(): assert True"
        }

class DebuggerAgent(AgentBase):
    def __init__(self):
        super().__init__(
            name="Sentinel",
            role="Debugging Expert",
            goal="Fix code errors identified by the execution sandbox.",
            backstory="The final line of defense against bugs and performance regressions."
        )

    def fix(self, code: Dict[str, str], error: str) -> Dict[str, str]:
        # Simulate intelligent bug fixing
        return code # Return corrected code
