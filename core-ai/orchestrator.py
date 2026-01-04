from typing import List, Dict, TypedDict, Annotated, Any
import operator
import uuid
from langgraph.graph import StateGraph, END
from agents.definitions import PlannerAgent, CoderAgent, DebuggerAgent
from agents.architect_agent import ArchitectAgent
from agents.security_agent import SecurityAgent
from sandbox.manager import SandboxManager
from state_manager import state_manager
from nexus_bridge import nexus
from logger import logger
from config import settings

class AgentState(TypedDict):
    project_id: str
    task: str
    spec: Any
    design: Dict[str, Any]
    code_files: Dict[str, str]
    errors: List[str]
    iteration: int
    nexus_conflicts: List[Dict[str, Any]]
    current_agent: str
    history: Annotated[List[str], operator.add]

class AutoForgeOrchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.architect = ArchitectAgent()
        self.coder = CoderAgent()
        self.debugger = DebuggerAgent()
        self.security = SecurityAgent()
        self.sandbox = SandboxManager()
        self._setup_graph()

    def _planner_node(self, state: AgentState):
        logger.info(f"[{state['project_id']}] Orion Prime initiating planning...")
        spec = self.planner.plan(state["task"])
        state_manager.save_state(state["project_id"], {**state, "current_agent": "Planner"})
        return {"spec": spec, "current_agent": "Planner", "history": ["Plan initiated by Orion Prime."]}

    def _architect_node(self, state: AgentState):
        logger.info(f"[{state['project_id']}] Atlas Void mapping system topology...")
        design = self.architect.design(state["spec"])
        return {"design": design, "current_agent": "Architect", "history": ["System topology mapped by Atlas Void."]}

    def _coder_node(self, state: AgentState):
        files = self.coder.code(state["design"])
        return {"code_files": files, "current_agent": "Coder", "history": ["Sovereign implementation synthesized by Cypher Neon."]}

    def _validator_node(self, state: AgentState):
        main_code = state["code_files"].get("app/main.py", "")
        result = self.sandbox.run_code("python", main_code)
        
        # Cross-language validation via Nexus
        conflicts = nexus.validate_interfaces({"core": {"endpoints": ["/api/v1/health"]}, "client": {"requests": ["/api/v1/health"]}})
        
        if result["error"]:
            return {"errors": [result["error"]], "nexus_conflicts": conflicts, "current_agent": "Sandbox", "history": [f"Detection: {result['error'][:50]}"]}
        return {"errors": [], "nexus_conflicts": conflicts, "current_agent": "Sandbox", "history": ["Execution verified."]}

    def _security_node(self, state: AgentState):
        audit = self.security.audit(state["code_files"])
        return {"current_agent": "Security", "history": [f"Audit Result: {'PASSED' if audit['passed'] else 'FAILED'}. Score: {audit['security_score']}"]}

    def _debugger_node(self, state: AgentState):
        corrected_code = self.debugger.fix(state["code_files"], state["errors"][-1])
        return {"code_files": corrected_code, "iteration": state["iteration"] + 1, "current_agent": "Debugger", "history": ["Deep-correction applied based on neural feedback."]}

    def _should_debug(self, state: AgentState):
        if state["errors"] and state["iteration"] < 3:
            return "debugger"
        return "security"

    def _setup_graph(self):
        workflow = StateGraph(AgentState)
        
        workflow.add_node("planner", self._planner_node)
        workflow.add_node("architect", self._architect_node)
        workflow.add_node("coder", self._coder_node)
        workflow.add_node("validator", self._validator_node)
        workflow.add_node("debugger", self._debugger_node)
        workflow.add_node("security", self._security_node)

        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "architect")
        workflow.add_edge("architect", "coder")
        workflow.add_edge("coder", "validator")
        workflow.add_conditional_edges("validator", self._should_debug)
        workflow.add_edge("debugger", "validator")
        workflow.add_edge("security", END)

        self.app = workflow.compile()

    def run(self, task: str):
        project_id = str(uuid.uuid4())[:8]
        initial_state = {
            "project_id": project_id,
            "task": task,
            "iteration": 0,
            "errors": [],
            "nexus_conflicts": [],
            "history": []
        }
        return self.app.invoke(initial_state)

if __name__ == "__main__":
    orchestrator = AutoForgeOrchestrator()
    orchestrator.run("Forge an enterprise sovereign service")
