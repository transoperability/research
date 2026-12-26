# RSA-OAEP plaintext limits across modulus and digest sizes

A reproducible conformance matrix for the RSAES-OAEP plaintext length bound in RFC 8017. Four modulus and digest combinations independently check the maximum accepted plaintext length and rejection of one extra byte.

## Replay

Requires Python 3.9 or later and OpenSSL 3.x.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verify.py
