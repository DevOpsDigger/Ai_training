from datetime import datetime
from app.models import ServiceHealth, RemediationAction
from app.utils.id_generator import generate_action_id


def execute_remediation(db, incident_id, service_name, action_type):
    service = db.query(ServiceHealth).filter(
        ServiceHealth.service_name == service_name
    ).first()

    if not service:
        service = ServiceHealth(service_name=service_name)
        db.add(service)
        db.commit()
        db.refresh(service)

    output = ""

    if action_type == "RESTART_SERVICE":
        service.status = "UP"
        service.memory_usage = 25.0
        service.error_rate = 0.0
        output = f"Service {service_name} restarted successfully."

    elif action_type == "SCALE_SERVICE":
        service.cpu_usage = 35.0
        output = f"Service {service_name} scaled from 1 replica to 3 replicas."

    elif action_type == "CLEAN_DISK":
        service.disk_usage = 40.0
        output = f"Temporary files cleaned for {service_name}."

    elif action_type == "ROLLBACK_RELEASE":
        service.error_rate = 0.0
        service.status = "UP"
        output = f"Service {service_name} rolled back to previous stable release."

    else:
        output = "No remediation action executed."

    service.last_updated = datetime.utcnow()

    action = RemediationAction(
        action_id=generate_action_id(),
        incident_id=incident_id,
        action_type=action_type,
        action_description=f"Executed {action_type} on {service_name}",
        status="SUCCESS",
        output=output
    )

    db.add(action)
    db.commit()
    db.refresh(action)

    return action