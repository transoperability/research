# Message-length and label checks for RSAES-OAEP

A local conformance replay of RSAES-OAEP with a fresh 2048-bit test key, SHA-256 and MGF1-SHA-256. Three valid lengths including the 190-byte boundary round-trip. A mismatched label is rejected for each ciphertext and a 191-byte plaintext is rejected. No test keys are retained in the archive.

## Replay

Run in the extracted folder with Python 3.9 or later and OpenSSL 3.x.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify.py

## Sources

- https://www.rfc-editor.org/rfc/rfc8017.html#section-7.1
