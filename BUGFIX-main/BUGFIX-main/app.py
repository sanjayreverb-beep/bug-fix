from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os

# Import local modules
import analyzer
from simulator import SystemStressor
import healer

app = FastAPI(title="Aegis-Predict API")

class AnalysisReport(BaseModel):
    filename: str
    risk_score: float
    complexity_stats: List[dict]
    system_status: dict
    predicted_bugs: List[dict]
    suggested_fix: Optional[str] = None
    health_grade: str = "Unknown"

@app.get("/")
def read_root():
    return {"message": "Welcome to Aegis-Predict Dashboard"}

@app.get("/scan")
def run_scan(target_file: str = "app.py"):
    """Runs a full scan of the code and system health."""
    if not os.path.exists(target_file):
        raise HTTPException(status_code=404, detail="Target file not found")

    # 1. Static Analysis
    analysis_results = analyzer.analyze_file(target_file)
    complexity_stats = analysis_results["function_stats"]
    security_issues = analysis_results["security_issues"]
    risky_functions = [f for f in complexity_stats if f["is_risky"]]
    
    # 2. System Simulation/Monitoring
    system_load = SystemStressor.get_current_load()
    
    # 3. Predict Bugs
    predicted_bugs = []
    if risky_functions:
        predicted_bugs.append({
            "type": "Performance Regression / Maintainability",
            "reason": f"High complexity in functions: {', '.join([f['name'] for f in risky_functions])}",
            "severity": "Medium"
        })
    
    for issue in security_issues:
        predicted_bugs.append({
            "type": "Security Flaw",
            "reason": issue,
            "severity": "High"
        })
    
    if system_load["status"] != "Healthy":
        predicted_bugs.append({
            "type": "Runtime Failure Prediction",
            "reason": "System resources are near limit (CPU/RAM > 90%)",
            "severity": "Critical"
        })

    # 4. Generate AI Fix for the first risky function (if any)
    suggested_fix = None
    if risky_functions:
        ai_fixer = healer.get_healer()
        # Mocking a code snippet for the first risky function
        code_snippet = f"def {risky_functions[0]['name']}(...): # complex logic here" 
        suggested_fix = ai_fixer.generate_fix(predicted_bugs[0]["reason"], code_snippet)

    risk_score = 0
    if complexity_stats:
        avg_complexity = sum([f["complexity"] for f in complexity_stats]) / len(complexity_stats)
        # Normalize: MI starts at 100 (best) and goes down. 
        # Here we just use the average complexity as a simple risk score base.
        risk_score = avg_complexity + (len(security_issues) * 5)

    return AnalysisReport(
        filename=target_file,
        risk_score=risk_score,
        complexity_stats=complexity_stats,
        system_status=system_load,
        predicted_bugs=predicted_bugs,
        suggested_fix=suggested_fix,
        health_grade=analysis_results["health_grade"]
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
