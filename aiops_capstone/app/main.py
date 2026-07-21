from fastapi import FastAPI

app = FastAPI(title="AI Ops Incident Triage Agent")

@app.get("/")
def home():
    return {"message": "AI Ops incident triage and self-healing agent is running"}

@app.post("/triage")
def triage_incident(payload: dict):
    incident_summary = payload.get("incident", "")
    severity = "high" if "critical" in incident_summary.lower() else "medium"
    return {
        "summary": incident_summary,
        "severity": severity,
        "suggested_action": "Restart affected service and validate health checks"
    }
