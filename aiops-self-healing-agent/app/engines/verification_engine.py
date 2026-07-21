from app.models import ServiceHealth


def verify_service_health(db, service_name):
    service = db.query(ServiceHealth).filter(
        ServiceHealth.service_name == service_name
    ).first()

    if not service:
        return {
            "status": "FAILED",
            "message": "Service health record not found"
        }

    if (
        service.status == "UP"
        and service.cpu_usage < 80
        and service.memory_usage < 80
        and service.disk_usage < 85
        and service.error_rate < 5
    ):
        return {
            "status": "SUCCESS",
            "message": "Service health is normal after remediation"
        }

    return {
        "status": "FAILED",
        "message": "Service health is still abnormal"
    }