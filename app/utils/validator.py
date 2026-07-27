import time

from config import settings


def validate_jwe_metadata(payload: dict) -> None:

    now = int(time.time())
    iat = payload.get("iat")
    exp = payload.get("exp")
    jti = payload.get("jti")

    if not isinstance(iat, int):
        raise ValueError("Invalid issued-at timestamp")

    if not isinstance(exp, int):
        raise ValueError("Invalid expiration timestamp")

    if not jti:
        raise ValueError("Missing request ID")

    if exp <= iat:
        raise ValueError("Invalid expiration time")

    if now < iat:
        raise ValueError("Request issued in the future")

    if now > exp:
        raise ValueError("Request has expired")

    if exp - iat > settings.encrypted_request_ttl_secs:
        raise ValueError("Request lifetime is too long")
