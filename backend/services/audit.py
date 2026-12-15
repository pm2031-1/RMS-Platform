
from sqlalchemy.ext.asyncio import AsyncSession

from models import AuditLog, User


async def log_action(
    db: AsyncSession,
    user: User,
    action: str,
    entity_type: str | None = None,
    entity_id: str | None = None,
    result: str = "success",
    details: dict | None = None,
):
    audit_entry = AuditLog(
        user_id=user.id,
        username=user.username,
        role=user.role,
        action=action,
        entity_type=entity_type,
        entity_id=entity_id,
        result=result,
        details=details,
    )

    db.add(audit_entry)
    await db.flush()

    return audit_entry
