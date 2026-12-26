# Reproduction archive

Modular Subset-Sum Deficits in ℤ/2ⁿℤ: Deficit-One Uniqueness and Fourier–Galois Lower Bounds

## Replay

Check file integrity with `shasum -a 256 -c SHA256SUMS`. Run these commands from the unpacked archive root. The numerical enumerators require Python 3.9 or newer and a C++17 compiler.

- `cd evidence && python3 -I -B verify.py`
- `cd evidence && python3 -I -B independent_odd_census.py`
- `cd evidence && python3 -I -B replay_extended_odd_census.py`
- `cd evidence && python3 -I -B replay_sign_census.py`
- `cd evidence && lean +leanprover/lean4:v4.35.0 -DwarningAsError=true ParityCollision.lean`

The finite calculations check the cases specified in the manuscript. The general arguments are in the manuscript.
