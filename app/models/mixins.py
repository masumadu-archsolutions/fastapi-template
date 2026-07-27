from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped, mapped_column


class AuthorMixin:
    created_by: Mapped[UUID | None] = mapped_column(nullable=True)
    updated_by: Mapped[UUID | None] = mapped_column(nullable=True)


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=True,
    )


class IsActiveMixin:
    is_active: Mapped[bool] = mapped_column(nullable=False, default=False)


class SoftDeleteMixin:
    """Mixin class to add soft delete functionality to models."""

    is_deleted: Mapped[bool] = mapped_column(nullable=False, default=False)
    deleted_by: Mapped[UUID] = mapped_column(nullable=True)
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    def delete(self):
        """Mark the record as deleted."""
        self.is_deleted = True
        self.deleted_at = datetime.now(timezone.utc)

    def undelete(self):
        """Restore the deleted record."""
        self.is_deleted = False
        self.deleted_at = None


class AuditMixin(IsActiveMixin, TimestampMixin, AuthorMixin):
    """
    Mixin class to add metadata fields (created_by, updated_by, created_at, updated_at)
    to models.
    """
