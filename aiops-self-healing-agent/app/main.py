from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import Base, engine, get_db
from app.models import Incident, Alert, RemediationAction, AuditLog, ServiceHealth
from app.services.incident_service import process_alert

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Tech-for-Tech AIOps Incident Triage & Self-Healing Agent",
    version="1.0.0"
)


class AlertRequest(BaseModel):
    service_name: str
    alert_type: str
    severity: str
    metric_name: str
    metric_value: float
    description: str


@app.get("/")
def home():
    return {
        "message": "AIOps Incident Triage & Self-Healing Agent is running"
    }


@app.get("/health")
def health():
    return {
        "status": "UP"
    }


@app.post("/alerts")
def create_alert(alert: AlertRequest, db: Session = Depends(get_db)):
    incident = process_alert(db, alert.dict())
    return {
        "message": "Alert processed successfully",
        "incident_id": incident.incident_id,
        "status": incident.status,
        "root_cause": incident.root_cause,
        "confidence_score": incident.confidence_score,
        "recommended_action": incident.recommended_action,
        "remediation_status": incident.remediation_status
    }


@app.get("/incidents")
def get_incidents(db: Session = Depends(get_db)):
    return db.query(Incident).all()


@app.get("/alerts")
def get_alerts(db: Session = Depends(get_db)):
    return db.query(Alert).all()


@app.get("/actions")
def get_actions(db: Session = Depends(get_db)):
    return db.query(RemediationAction).all()


@app.get("/audit-logs")
def get_audit_logs(db: Session = Depends(get_db)):
    return db.query(AuditLog).all()


@app.get("/service-health")
def get_service_health(db: Session = Depends(get_db)):
    return db.query(ServiceHealth).all()