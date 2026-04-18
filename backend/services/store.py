from typing import Dict, Any

# Global in-memory dictionary to store audit states.
ACTIVE_AUDITS: Dict[str, Dict[str, Any]] = {}

def store_audit(audit_id: str, data: Dict[str, Any], results: Dict[str, Any] = None):
    ACTIVE_AUDITS[audit_id] = {**data, "results": results}

def update_audit_results(audit_id: str, results: Dict[str, Any]):
    if audit_id in ACTIVE_AUDITS:
        ACTIVE_AUDITS[audit_id]["results"] = results

def update_mitigation_results(audit_id: str, mitigation_res: Dict[str, Any]):
    if audit_id in ACTIVE_AUDITS:
        ACTIVE_AUDITS[audit_id]["mitigation_results"] = mitigation_res

def get_audit(audit_id: str) -> Dict[str, Any]:
    return ACTIVE_AUDITS.get(audit_id)

def get_audit_results(audit_id: str) -> Dict[str, Any]:
    audit = ACTIVE_AUDITS.get(audit_id)
    return audit.get("results") if audit else None
