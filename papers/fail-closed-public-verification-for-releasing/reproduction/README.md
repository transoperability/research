# Fail-closed public verification for releasing RSA-PSS signatures

An isolated test of a verify-before-release wrapper for RSASSA-PSS with a temporary 2048-bit key. The result is scoped to SHA-256 and a 32-byte salt and shows fail-closed behavior when verification fails.

From the unpacked root:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verify.py

Python 3.9 or later is required. OpenSSL 3.x must be on the executable search path.
