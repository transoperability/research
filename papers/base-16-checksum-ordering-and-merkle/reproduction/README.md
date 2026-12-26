# Base-16 checksum ordering and Merkle membership verification

An exact digit-ordering lemma for the three-digit checksum underlying base-16 Winternitz encodings. A separate SHA-256 Merkle membership example checks every leaf position and rejects altered paths.

## Replay

Requires Python 3.9 or later.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verify.py
