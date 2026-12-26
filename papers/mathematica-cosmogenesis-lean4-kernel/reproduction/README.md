# Reproduction archive

A Cleared-Denominator Sum-of-Squares Identity and Finite Atomic Moment Necessities on Signed Split Domains

## Replay

Check file integrity with `shasum -a 256 -c SHA256SUMS`. Run these commands from the unpacked archive root. The Python verification requires Python 3.9 or newer.

- `cd evidence && python3 -I -B verify.py`
- `cd evidence && lean +leanprover/lean4:v4.35.0 -DwarningAsError=true CosmogenesisMixedCone.lean`

The finite calculations check the cases specified in the manuscript. The general arguments are in the manuscript.
