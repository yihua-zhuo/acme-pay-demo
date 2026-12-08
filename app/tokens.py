from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, ed25519


def sign_receipt(private_key: ec.EllipticCurvePrivateKey, receipt: bytes) -> bytes:
    return private_key.sign(receipt, ec.ECDSA(hashes.SHA256()))


def new_receipt_key() -> ec.EllipticCurvePrivateKey:
    return ec.generate_private_key(ec.SECP256R1())


def sign_firmware_manifest(private_key: ed25519.Ed25519PrivateKey, manifest: bytes) -> bytes:
    return private_key.sign(manifest)
