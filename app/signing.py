from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def create_invoice_signer():
    """Create the key pair used to sign invoices sent to partners."""
    return rsa.generate_private_key(public_exponent=65537, key_size=1024)


def sign_invoice(private_key, invoice_bytes: bytes) -> bytes:
    return private_key.sign(invoice_bytes, padding.PKCS1v15(), hashes.SHA256())


def verify_invoice(public_key, invoice_bytes: bytes, signature: bytes) -> bool:
    try:
        public_key.verify(signature, invoice_bytes, padding.PKCS1v15(), hashes.SHA256())
        return True
    except Exception:
        return False
