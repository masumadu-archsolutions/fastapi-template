from pathlib import Path

from jwcrypto import jwk

from app import settings

KEY_ID = settings.current_encryption_id
KEYS_DIR = f"{settings.app_root}/keys"


def main():
    if Path(KEYS_DIR).exists():
        return
    private_key = jwk.JWK.generate(kty="RSA", size=3072)
    private_key["kid"] = KEY_ID
    public_key = jwk.JWK.from_json(private_key.export_public())
    public_key["kid"] = KEY_ID
    Path(KEYS_DIR).mkdir(exist_ok=True)
    Path(f"{KEYS_DIR}/private_{KEY_ID}.json").write_text(private_key.export_private())
    Path(f"{KEYS_DIR}/public_{KEY_ID}.json").write_text(public_key.export_public())


if __name__ == "__main__":
    main()
