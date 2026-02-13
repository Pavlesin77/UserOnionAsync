from app.extensions import db
from app.infrastructure.db.models import AuditLog
from datetime import datetime, timezone


def create_audit_log(actor_id, target_id, action):
    """
    Kreira zapis u tabeli audit log sa osnovnim informacijama o događaju.
    """
    log_entry = AuditLog(
        actor_user_id=actor_id,
        target_user_id=target_id,
        action=action,
        created_at=datetime.now(timezone.utc)
    )
    db.session.add(log_entry)
    db.session.commit()
