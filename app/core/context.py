from contextvars import ContextVar
from typing import Optional
from uuid import UUID

# holds the current request’s user ID (our app’s UUID, i.e. "preferred_username")
_current_user_id: ContextVar[Optional[UUID]] = ContextVar(
    "current_user_id", default=None
)


# Holds the calling internal service name (e.g., "order_service", "product_service")
_internal_service_name: ContextVar[Optional[str]] = ContextVar(
    "internal_service_name", default=None
)


def set_current_user_id(user_id: UUID) -> None:
    _current_user_id.set(user_id)


def get_current_user_id() -> Optional[UUID]:
    return _current_user_id.get()


def set_calling_service_name(service_name: str) -> None:
    _internal_service_name.set(service_name)


def get_calling_service_name() -> Optional[str]:
    return _internal_service_name.get()
