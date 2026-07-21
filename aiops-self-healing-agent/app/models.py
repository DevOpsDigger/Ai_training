from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from app.database import Base


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    alert_id = Column(String, unique=True, index=True)
    service_name = Column(String)
    alert_type = Column(String)
    severity = Column(String)
    metric_name = Column(String)
    metric_value = Column(Float)
    description = Column(Text)
    status = Column(String, default="OPEN")
    created_at = Column(DateTime, default=datetime.utcnow)


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    incident_id = Column(String, unique=True, index=True)
    service_name = Column(String)
    severity = Column(String)
    status = Column(String, default="OPEN")
    root_cause = Column(Text)
    confidence_score = Column(Float)
    recommended_action = Column(String)
    remediation_status = Column(String, default="NOT_STARTED")
    created_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)


class RemediationAction(Base):
    __tablename__ = "remediation_actions"

    id = Column(Integer, primary_key=True, index=True)
    action_id = Column(String, unique=True, index=True)
    incident_id = Column(String)
    action_type = Column(String)
    action_description = Column(Text)
    status = Column(String)
    output = Column(Text)
    executed_at = Column(DateTime, default=datetime.utcnow)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    incident_id = Column(String)
    event_type = Column(String)
    message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class ServiceHealth(Base):
    __tablename__ = "service_health"

    id = Column(Integer, primary_key=True, index=True)
    service_name = Column(String, unique=True)
    cpu_usage = Column(Float, default=10.0)
    memory_usage = Column(Float, default=20.0)
    disk_usage = Column(Float, default=30.0)
    error_rate = Column(Float, default=0.0)
    status = Column(String, default="UP")
    last_updated = Column(DateTime, default=datetime.utcnow)