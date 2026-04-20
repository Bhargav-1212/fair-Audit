from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import List
import pandas as pd
import io
import uuid
from backend.models.schemas import AuditResponse
from backend.services.preprocessor import preprocess_data
from backend.services.bias_engine import run_bias_analysis

from backend.services.store import get_audit_results, get_audit, update_audit_results
from backend.services.gemini_service import generate_bias_explanation

router = APIRouter()

@router.get("/{audit_id}/analysis")
async def get_audit_analysis(audit_id: str):
    audit_data = get_audit(audit_id)
    if not audit_data:
        raise HTTPException(status_code=404, detail="Audit not found")
    
    results = audit_data.get("results")
    sensitive_attrs = audit_data.get("sensitive_attrs")
    
    # Generate expensive AI explanation on demand
    explanation = generate_bias_explanation(results["metrics"], sensitive_attrs)
    
    # Persist the explanation
    results["gemini_explanation"] = explanation
    update_audit_results(audit_id, results)
    
    return {"explanation": explanation}

# In-memory store for session metadata
audit_history = []

@router.get("/history")
async def get_history():
    return [
        {
            "id": h["id"],
            "date": "2026-04-08",
            "dataset": "Uploaded_Dataset.csv",
            "model_type": "Classification",
            "overall_score": h["overall_score"],
            "status": "PASS" if h["overall_score"] > 0.9 else "WARNING" if h["overall_score"] > 0.8 else "FAIL"
        }
        for h in audit_history
    ]

@router.get("/{audit_id}", response_model=AuditResponse)
async def read_audit(audit_id: str):
    results = get_audit_results(audit_id)
    if not results:
        raise HTTPException(status_code=404, detail="Audit not found")
    return results

@router.post("/run", response_model=AuditResponse)
async def run_audit(
    file: UploadFile = File(...),
    sensitive_attributes: str = Form(...),
    target_column: str = Form(...),
    positive_label: str = Form(...)
):
    try:
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode("utf-8")))
        
        sensitive_attrs = [attr.strip() for attr in sensitive_attributes.split(",") if attr.strip()]
        
        df, log = preprocess_data(df, target_column, sensitive_attrs)
        result_dict = run_bias_analysis(df, sensitive_attrs, target_column, positive_label)
        
        # Track history
        audit_history.append({
            "id": result_dict["id"],
            "overall_score": result_dict["overall_score"]
        })
        
        return result_dict
    except Exception as e:
        # Pass meaningful errors like "Label not found" directly to frontend
        raise HTTPException(status_code=400, detail=str(e))

