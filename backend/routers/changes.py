from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Change
from schemas import Change as ChangeSchema
from openapi_examples import CHANGES_EXAMPLE_ROWS as EXAMPLE_ROWS
from typing import List

router = APIRouter(prefix="/api/changes", tags=["changes"])

# S26 — synthetic events, one per detected kind. entity_id is a port
# label for service events and a module id for resident events —
# exactly the axes the Changes feed filters on (S16a). S35 adds the
# machine kind: a reboot, inferred when uptime falls below the gap
# since the previous scan. Nothing here is read from the serving host.
# S37 — payloads moved to openapi_examples.py: FastAPI's example
# sanitizer drops null keys, and the service_started row's stated
# "old_value": null is the shape a fresh start actually ships with.

@router.get(
    "/",
    response_model=List[ChangeSchema],
    summary="Recent detected changes",
    responses={200: {
        "description": (
            "The newest `limit` events, newest first. The log holds "
            "only diffs between successive scans — a service and "
            "module that never change produce no rows. The first scan "
            "on an empty database seeds a baseline instead of "
            "flooding the log with 'started' events."
        ),
        "content": {"application/json": {"example": EXAMPLE_ROWS}},
    }},
)
def get_changes(limit: int = 50, db: Session = Depends(get_db)):
    """Get recent changes"""
    return db.query(Change).order_by(Change.timestamp.desc()).limit(limit).all()

@router.get(
    "/by-type/{change_type}",
    response_model=List[ChangeSchema],
    summary="Changes filtered by event type",
    responses={200: {
        "description": (
            "Same rows as the feed, narrowed to one change_type. An "
            "unknown type is not an error — it is an honest empty "
            "list."
        ),
        "content": {"application/json": {"example": EXAMPLE_ROWS[:1]}},
    }},
)
def get_changes_by_type(change_type: str, limit: int = 50, db: Session = Depends(get_db)):
    """Get changes by type"""
    return db.query(Change).filter(
        Change.change_type == change_type
    ).order_by(Change.timestamp.desc()).limit(limit).all()
