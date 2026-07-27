from app.security import KeyManager
from config import settings


class EncryptedResourceController:
    def __init__(self, key_manager: KeyManager):
        self.key_manager = key_manager.get_public_key(settings.current_encryption_id)

    def encryption_key(self):
        return {
            "key_id": settings.current_encryption_id,
            "key": self.key_manager.export_public(),
            "alg": settings.encryption_algorithm,
            "enc": settings.encryption_method,
        }

    def process_encrypted_request(self, data: dict):
        return {"data": data, "is_processed": True}

    def encrypted_response(self):
        return {"data": {"name": "test"}, "is_processed": True}
