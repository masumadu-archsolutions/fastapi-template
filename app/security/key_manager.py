from pathlib import Path

from jwcrypto import jwk

from config import settings


class KeyManager:

    def __init__(self, key_directory: str = "keys"):
        self.key_directory = Path(f"{settings.app_root}/{key_directory}")
        self.private_keys: dict[str, jwk.JWK] = {}
        self.public_keys: dict[str, jwk.JWK] = {}
        self._load_keys()

    def _load_keys(self):
        for path in self.key_directory.glob("private_*.json"):
            key_id = path.stem.removeprefix("private_")
            self.private_keys[key_id] = jwk.JWK.from_json(path.read_text())

        for path in self.key_directory.glob("public_*.json"):
            key_id = path.stem.removeprefix("public_")
            self.public_keys[key_id] = jwk.JWK.from_json(path.read_text())

    def get_public_key(self, key_id: str) -> jwk.JWK:
        try:
            return self.public_keys[key_id]
        except KeyError:
            raise ValueError(f"Unknown key ID: {key_id}")

    def get_private_key(self, key_id: str) -> jwk.JWK:

        try:
            return self.private_keys[key_id]
        except KeyError:
            raise ValueError(f"Unknown key ID: {key_id}")
