import json
import time
import uuid
from typing import Any

from fastapi import Response
from jwcrypto import jwe, jwk

from config import settings


class EncryptResponse(Response):
    media_type = "application/json"

    def __init__(self, content: dict, status: int = 200):
        self.content = content
        self.client_public_key = jwk.JWK.from_json(
            open(
                f"{settings.app_root}/keys/public_{settings.current_encryption_id}.json"
            ).read()
        )
        super().__init__(
            content=content, status_code=status, media_type=self.media_type
        )

    def render(self, content: Any) -> bytes:
        now = int(time.time())
        payload = {
            "iat": now,
            "exp": now + settings.encrypted_request_ttl_secs,
            "jti": str(uuid.uuid4()),
            "data": content,
        }
        token = jwe.JWE(
            json.dumps(payload).encode(),
            protected={
                "alg": settings.encryption_algorithm,
                "enc": settings.encryption_method,
                "kid": settings.current_encryption_id,
            },
        )
        token.add_recipient(self.client_public_key)
        encrypted_payload = token.serialize(compact=True)
        encrypted_response = {
            "payload": encrypted_payload,
            "idempotency_key": str(uuid.uuid4()),
        }
        return json.dumps(encrypted_response).encode()
