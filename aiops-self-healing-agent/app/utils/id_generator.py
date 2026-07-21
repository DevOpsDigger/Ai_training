import uuid


def generate_alert_id():
    return "ALERT-" + str(uuid.uuid4())[:8].upper()


def generate_incident_id():
    return "INC-" + str(uuid.uuid4())[:8].upper()


def generate_action_id():
    return "ACT-" + str(uuid.uuid4())[:8].upper()