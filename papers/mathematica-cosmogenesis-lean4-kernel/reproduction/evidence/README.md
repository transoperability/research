# Reproduction

Run from the evidence directory with Python 3.9 or newer.

- `python3 -I -B -O verify.py`

The finite checks support the indicated examples. The general arguments are in the manuscript.
Check the attached integer and finite-list declarations with `lean +leanprover/lean4:v4.35.0 -DwarningAsError=true CosmogenesisMixedCone.lean`. The recorded axiom list covers the named declarations.
