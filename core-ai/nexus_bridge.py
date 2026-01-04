from typing import Dict, Any, List

class NexusBridge:
    """Validates interfaces between different services and languages."""
    
    def validate_interfaces(self, services: Dict[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Checks for API contract mismatches between services.
        Example: Frontend expects '/api/v1/data' but backend provides '/api/data'.
        """
        conflicts = []
        # Mocking validation logic
        exposed_endpoints = []
        consumed_endpoints = []
        
        for name, service in services.items():
            if "api" in name or "backend" in name:
                exposed_endpoints.extend(service.get("endpoints", []))
            if "frontend" in name or "client" in name:
                consumed_endpoints.extend(service.get("requests", []))
                
        for endpoint in consumed_endpoints:
            if endpoint not in exposed_endpoints:
                conflicts.append({
                    "type": "Interface Mismatch",
                    "severity": "HIGH",
                    "description": f"Consumer expects endpoint '{endpoint}' which is not exposed by any service."
                })
                
        return conflicts

nexus = NexusBridge()
