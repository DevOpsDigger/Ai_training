from app.models import AuditLog


def create_audit_log(db, incident_id, event_type, message):
    audit = AuditLog(
        incident_id=incident_id,
        event_type=event_type,
        message=message
    )
    db.add(audit)
    db.commit()
    db.refresh(audit)
    return audit