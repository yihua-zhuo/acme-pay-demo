import os

from app import keys, passwords, secure_reference, signing, tokens


def run() -> None:
    signer = signing.create_invoice_signer()
    invoice = b'{"invoice": 1042, "total": "180.00"}'
    signature = signing.sign_invoice(signer, invoice)
    print("invoice signed:", signing.verify_invoice(signer.public_key(), invoice, signature))

    stored = passwords.hash_password("correct horse battery staple")
    print("password ok:", passwords.check_password("correct horse battery staple", stored))

    secret = os.environ.get("WEBHOOK_SECRET", "").encode()
    print("webhook signature:", passwords.webhook_signature(secret, invoice))

    print("session token:", keys.issue_session_token("user-17")[:20], "...")

    receipt_key = tokens.new_receipt_key()
    print("receipt signed:", len(tokens.sign_receipt(receipt_key, invoice)), "bytes")

    archive_signer = secure_reference.create_archive_signer()
    print("archive key bits:", archive_signer.key_size)


if __name__ == "__main__":
    run()
