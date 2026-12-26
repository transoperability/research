# Reproducibility companion

Identifiability and Focusing in Nanocrystal Growth Models

Run `shasum -a 256 -c SHA256SUMS` and `python3 -I -B -O verify.py` from this folder. The verifier checks the examples indicated in its output. The paper contains the general proofs. `Identities.lean` checks selected algebraic identities with Lean 4.35.0 and Mathlib. Use `lake env lean /path/to/Identities.lean` in a compatible Mathlib project.


