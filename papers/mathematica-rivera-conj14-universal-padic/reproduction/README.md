# Reproduction archive

Universal p-adic Valuations of Signed Permutation Root Counts and a Self-Contained Proof of Rivera's Conjecture 1.4

## Replay

Check file integrity with `shasum -a 256 -c SHA256SUMS`. Run these commands from the unpacked archive root. The Python verification requires Python 3.9 or newer.

- `cd evidence && python3 -I -B verify.py`
- `cd evidence && python3 -I -B integer_recurrence_check.py`
- `cd evidence && lean +leanprover/lean4:v4.35.0 -DwarningAsError=true RiveraConj14PadicUniversal.lean`

The finite calculations check the cases specified in the manuscript. The general arguments are in the manuscript.
