from pydantic import BaseModel


class PayloadSchema(BaseModel):
    name: str
    status: str


class EncryptedResourceSchema(BaseModel):
    payload: str
    idempotency_key: str
