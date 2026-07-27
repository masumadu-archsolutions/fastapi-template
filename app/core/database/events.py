# app/db/events.py

from datetime import datetime, timezone

from sqlalchemy import event
from sqlalchemy import inspect as sa_inspect
from sqlalchemy.orm import Session
from sqlalchemy.orm.state import InstanceState

from app.core.context import get_current_user_id
from app.models.mixins import AuditMixin, SoftDeleteMixin


@event.listens_for(Session, "before_flush")
def _audit_stamp(session: Session, flush_context, instances):
    """
    Stamp created_by, updated_by, deleted_by, deleted_at only if those
    columns actually exist on the model’s table.
    """

    actor = get_current_user_id()
    now = datetime.now(timezone.utc)
    audit_bases = (AuditMixin, SoftDeleteMixin)

    # For every new object…
    for obj in session.new:
        if not isinstance(obj, audit_bases):
            continue

        mapper = sa_inspect(obj.__class__)
        tbl_cols = set(mapper.columns.keys())

        if "created_by" in tbl_cols:
            obj.created_by = actor
        if "updated_by" in tbl_cols:
            obj.updated_by = actor

        # If it’s already marked deleted at insert time…
        if "is_deleted" in tbl_cols and getattr(obj, "is_deleted", False):
            if "deleted_by" in tbl_cols:
                obj.deleted_by = actor
            if "deleted_at" in tbl_cols:
                obj.deleted_at = now

    # For every dirty (updated) object…
    for obj in session.dirty:
        if not isinstance(obj, audit_bases):
            continue

        mapper = sa_inspect(obj.__class__)
        tbl_cols = set(mapper.columns.keys())
        state: InstanceState = sa_inspect(obj)

        # Skip objects that SQLAlchemy doesn’t think really changed
        if not state.modified:
            continue

        # Stamp updated_by if present
        if "updated_by" in tbl_cols:
            obj.updated_by = actor

        # Detect a flip from False → True on is_deleted
        if "is_deleted" in tbl_cols:
            hist = state.get_history("is_deleted", True)
            if hist.has_changes() and hist.added and not hist.deleted:
                if "deleted_by" in tbl_cols:
                    obj.deleted_by = actor
                if "deleted_at" in tbl_cols:
                    obj.deleted_at = now
