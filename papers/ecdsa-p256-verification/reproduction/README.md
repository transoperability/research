# Public verification of two P-256 signature vectors

An OpenSSL replay of the two SHA-256 signatures on the NIST P-256 curve published in RFC 6979 Appendix A.2.5. Both public signatures verify. A one-bit message change and a zero first signature coordinate are rejected for each case. The archive contains only public verification inputs.

## Replay

Run in the extracted folder with Python 3.9 or later and OpenSSL 3.x.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify.py

## Sources

- https://www.rfc-editor.org/rfc/rfc6979.html#appendix-A.2.5
