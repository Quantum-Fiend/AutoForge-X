from typing import List, Dict, Any
from .definitions import AgentBase

class SecurityAgent(AgentBase):
    def __init__(self):
        super().__init__(
            name="Valkyrie",
            role="Cybersecurity Architect",
            goal="Analyze generated code for vulnerabilities, secrets, and anti-patterns.",
            backstory="Elite security researcher dedicated to zero-trust architecture and secure coding standards."
        )

    def audit(self, code_files: Dict[str, str]) -> Dict[str, Any]:
        """Performs a simulated security audit on the generated files."""
        vulnerabilities = []
        scores = {"security": 0.95, "quality": 0.92}
        
        for filename, content in code_files.items():
            # Mock secret detection
            if "TODO" in content:
                vulnerabilities.append({"file": filename, "type": "Information Disclosure", "severity": "LOW"})
            if "eval(" in content:
                vulnerabilities.append({"file": filename, "type": "Remote Code Execution", "severity": "CRITICAL"})
        
        return {
            "vulnerabilities": vulnerabilities,
            "security_score": scores["security"] if not vulnerabilities else 0.45,
            "passed": len(vulnerabilities) == 0
        }
