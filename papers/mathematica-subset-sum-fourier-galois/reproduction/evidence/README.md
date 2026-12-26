# Reproduction

Run from the evidence directory with Python 3.9 or newer.

- `python3 -I -B -O verify.py`
- `python3 -I -B -O independent_odd_census.py`
- `python3 -I -B -O replay_extended_odd_census.py`
- `python3 -I -B -O replay_sign_census.py`

The enumerator also needs a C++17 compiler available as `c++` or through `CXX`. Keep the data directory next to the scripts.

The finite checks support the indicated examples. The general arguments are in the manuscript.
Check the attached integer and finite-list declarations with `lean +leanprover/lean4:v4.35.0 -DwarningAsError=true ParityCollision.lean`. The recorded axiom list covers the named declarations.
