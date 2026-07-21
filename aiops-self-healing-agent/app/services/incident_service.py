from datetime import datetime
from sqlalchemy.orm import Session

from app.models import Alert, Incident, ServiceHealth


def process_alert(db: Session, alert_data: dict):
    alert = Alert(
        alert_id=f"{alert_data['service_name']}-{alert_data['alert_type']}-{int(datetime.utcnow().timestamp())}",
        service_name=alert_data["service_name"],
        alert_type=alert_data["alert_type"],
        severity=alert_data["severity"],
        metric_name=alert_data["metric_name"],
        metric_value=alert_data["metric_value"],
        description=alert_data["description"],
        status="OPEN",
    )
    db.add(alert)
    db.flush()

    incident = Incident(
        incident_id=f"INC-{alert.id}",
        service_name=alert.service_name,
        severity=alert.severity,
        status="OPEN",
        root_cause=f"Detected {alert.alert_type} on {alert.service_name}",
        confidence_score=0.8,
        recommended_action="Investigate service health and restart if needed",
        remediation_status="NOT_STARTED",
    )
    db.add(incident)

    service_health = (
        db.query(ServiceHealth)
        .filter(ServiceHealth.service_name == alert.service_name)
        .first()
    )
    if not service_health:
        service_health = ServiceHealth(service_name=alert.service_name)
        db.add(service_health)

    service_health.status = "DEGRADED" if alert.severity.upper() in {"WARNING", "CRITICAL"} else "UP"
    service_health.error_rate = max(service_health.error_rate or 0.0, float(alert.metric_value))

    db.commit()
    db.refresh(alert)
    db.refresh(incident)
    return incident
