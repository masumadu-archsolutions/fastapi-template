import json

from fastapi import Request
from jwcrypto import jwe
from jwcrypto.common import json_decode

from app.security import KeyManager
from app.utils import validate_jwe_metadata
from config import settings


class DecryptRequest:

    def __init__(self, key_manager: KeyManager):
        self.key_manager = key_manager

    async def __call__(self, request: Request):
        request_data = await request.json()
        jwe_object = jwe.JWE()
        jwe_object.deserialize(request_data.get("payload"))
        protected_header = json_decode(jwe_object.objects["protected"])
        if protected_header.get("alg") != settings.encryption_algorithm:
            raise ValueError("Unsupported key encryption algorithm")

        if protected_header.get("enc") != settings.encryption_method:
            raise ValueError("Unsupported content encryption algorithm")
        key_id = protected_header.get("kid")

        if not key_id:
            raise ValueError("Missing key ID")

        private_key = self.key_manager.get_private_key(key_id)

        jwe_object.decrypt(private_key)
        payload = json.loads(jwe_object.payload)
        validate_jwe_metadata(payload)
        request.state.payload = payload
        return request
