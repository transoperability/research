# Reproduction

Run from the evidence directory with Python 3.9 or newer.

- `python3 -I -B -O verify.py`
- `python3 -I -B -O integer_recurrence_check.py`

The finite checks support the indicated examples. The general arguments are in the manuscript.
Check the attached integer and finite-list declarations with `lean +leanprover/lean4:v4.35.0 -DwarningAsError=true RiveraConj14PadicUniversal.lean`. The recorded axiom list covers the named declarations.
