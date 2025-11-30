# crypto.py

from typing import Union

def _generate_keystream(key: bytes, length: int) -> bytes:
    """
    Membuat keystream dari key dengan cara mengulang key
    sampai panjangnya sama dengan data.
    """
    if len(key) == 0:
        raise ValueError("Key tidak boleh kosong")

    keystream = (key * (length // len(key) + 1))[:length]
    return keystream


def xor_stream_encrypt(plaintext: str, key: str) -> bytes:
    """
    Enkripsi plaintext (string) dengan XOR stream.
    Hasil: bytes (ciphertext).
    """
    data_bytes = plaintext.encode("utf-8")
    key_bytes = key.encode("utf-8")

    keystream = _generate_keystream(key_bytes, len(data_bytes))
    cipher_bytes = bytes([b ^ k for b, k in zip(data_bytes, keystream)])
    return cipher_bytes


def xor_stream_decrypt(ciphertext: Union[bytes, bytearray], key: str) -> str:
    """
    Dekripsi ciphertext (bytes) dengan XOR stream.
    Hasil: string (plaintext).
    """
    if ciphertext is None:
        return ""

    key_bytes = key.encode("utf-8")
    keystream = _generate_keystream(key_bytes, len(ciphertext))

    plain_bytes = bytes([c ^ k for c, k in zip(ciphertext, keystream)])
    return plain_bytes.decode("utf-8", errors="replace")