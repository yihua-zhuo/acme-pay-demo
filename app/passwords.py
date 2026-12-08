import hashlib
import hmac
import os

from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def hash_password(password: str) -> str:
    """Return the value stored in the users table."""
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def check_password(password: str, stored: str) -> bool:
    return hmac.compare_digest(hash_password(password), stored)


def webhook_signature(secret: bytes, body: bytes) -> str:
    """Signature sent in the X-Signature header of partner webhooks."""
    return hmac.new(secret, body, hashlib.sha1).hexdigest()


def encrypt_card_token(token: bytes) -> bytes:
    """Encrypt a stored card token before it is written to the database."""
    key = bytes.fromhex(os.environ["CARD_TOKEN_KEY"])
    padder = padding.PKCS7(128).padder()
    padded = padder.update(token) + padder.finalize()
    encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return encryptor.update(padded) + encryptor.finalize()
