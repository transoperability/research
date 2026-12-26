# A conformance check for HMAC-SHA-256

A repeatable interoperability check for the seven HMAC-SHA-256 reference cases in RFC 4231, including the truncated tag. Two calculation paths agree on all seven vectors. Altered and shortened tags are rejected in all seven cases.

## Replay

Use Python 3.9 or newer and run from the extracted directory.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify.py

The verifier returns a nonzero exit code if any check fails.

## Sources

- https://www.rfc-editor.org/rfc/rfc4231.html
- https://www.rfc-editor.org/rfc/rfc2104.html
