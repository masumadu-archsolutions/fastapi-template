import uuid

from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

from .mixins import AuditMixin, SoftDeleteMixin


class ResourceModel(Base, AuditMixin, SoftDeleteMixin):
    __tablename__ = "resources"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[str] = mapped_column(nullable=False)
