"""Ejemplo de verificación de firma HMAC-SHA256 para Webhooks de Data Pathline."""

import hashlib
import hmac


def verificar_firma(secret_hmac: str, raw_body: bytes, x_signature: str) -> bool:
    """Valida la cabecera X-Signature (formato: sha256=<hex>)."""
    expected = "sha256=" + hmac.new(
        secret_hmac.encode("utf-8"),
        raw_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, x_signature)


if __name__ == "__main__":
    secret = "tu_secret_hmac"
    payload = b'{"evento":"prueba","ok":true}'
    sig = "sha256=" + hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    print("Firma válida:", verificar_firma(secret, payload, sig))
