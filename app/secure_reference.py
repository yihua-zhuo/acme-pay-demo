import os

from cryptography.hazmat.primitives import hashes, hmac as crypto_hmac
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def create_archive_signer():
    return rsa.generate_private_key(public_exponent=65537, key_size=3072)


def derive_password_hash(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    salt = salt or os.urandom(16)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=600_000)
    return salt, kdf.derive(password.encode("utf-8"))


def seal(key: bytes, plaintext: bytes) -> bytes:
    nonce = os.urandom(12)
    return nonce + AESGCM(key).encrypt(nonce, plaintext, None)


def sign_payload(secret: bytes, body: bytes) -> bytes:
    mac = crypto_hmac.HMAC(secret, hashes.SHA256())
    mac.update(body)
    return mac.finalize()
