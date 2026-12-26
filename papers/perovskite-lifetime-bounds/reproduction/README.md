# Reproducibility companion

Lifetime Bounds for Perovskite Solar Cells from Incomplete Degradation Data

Run `shasum -a 256 -c SHA256SUMS` and `python3 -I -B -O verify.py` from this folder. The verifier checks the examples indicated in its output. The paper contains the general proofs. `Identities.lean` checks selected algebraic identities with Lean 4.35.0 and Mathlib. Use `lake env lean /path/to/Identities.lean` in a compatible Mathlib project.

The derived forecast ledger excerpt uses MPPT data from Hartono et al., DOI 10.5281/zenodo.8185883. It preserves no original curve file and allows reproduction of the reported matched-cohort and censoring tabulations.
