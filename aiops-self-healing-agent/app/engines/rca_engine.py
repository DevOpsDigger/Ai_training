def perform_rca(alert_type, metric_name, metric_value, service_name):
    if alert_type == "HIGH_CPU":
        return {
            "root_cause": f"High CPU usage detected on {service_name}. Possible resource saturation.",
            "confidence_score": 0.90,
            "recommended_action": "SCALE_SERVICE"
        }

    if alert_type == "HIGH_MEMORY":
        return {
            "root_cause": f"High memory usage detected on {service_name}. Possible memory leak.",
            "confidence_score": 0.85,
            "recommended_action": "RESTART_SERVICE"
        }

    if alert_type == "HIGH_DISK":
        return {
            "root_cause": f"High disk usage detected on {service_name}. Temporary files or logs may be consuming storage.",
            "confidence_score": 0.88,
            "recommended_action": "CLEAN_DISK"
        }

    if alert_type == "SERVICE_DOWN":
        return {
            "root_cause": f"{service_name} is down. Application process may have crashed.",
            "confidence_score": 0.95,
            "recommended_action": "RESTART_SERVICE"
        }

    if alert_type == "HIGH_ERROR_RATE":
        return {
            "root_cause": f"High error rate detected on {service_name}. Possible bad deployment or dependency failure.",
            "confidence_score": 0.82,
            "recommended_action": "ROLLBACK_RELEASE"
        }

    return {
        "root_cause": "Unknown issue. Manual investigation required.",
        "confidence_score": 0.40,
        "recommended_action": "ESCALATE_TO_HUMAN"
    }
