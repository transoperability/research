# Two inverse identities for a Feistel round

A formal check of both inverse identities for one Feistel round on an additive group. Exhaustive verification on two-bit halves checks 256 round functions and 8192 round-trip identities. The result establishes structural invertibility for the stated map.

## Replay

Run in the extracted folder with Python 3.9 or later.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify.py

The optional formal check uses Lean 4.35.0 and an existing Mathlib project. Run `lake env lean -DwarningAsError=true <path>/InvertRound.lean` from that project. Both declarations report only `propext`.

## Sources

- https://doi.org/10.1137/0217022
