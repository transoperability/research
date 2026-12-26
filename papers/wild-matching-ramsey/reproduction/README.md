# Wild-Matching Ramsey Numbers: Conjecture 2.2 for K3, Exact C4 Values, and Long Cycles

Version: 1.0.0 (December 25, 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, transoperability.com · .org, ORCID 0009-0007-6512-3326)

Target paper: Nicholas Crawford, Aleyah Dawkins, Emily Heath, Owen Henderschedt, and Coy Schwieder,
"Wild-matching Ramsey numbers", arXiv:2612.40025v1 (23 Dec 2026).

## Contents
- `wild-matching-ramsey-1.0.0.pdf`: compiled 8-page US Letter manuscript.
- `paper/main.tex`: LaTeX source.
- `code/independent_check_wild_matching.py`: independent pure-Python verifier of record for K3 blow-up witnesses, srg(16,6,2,2) quotients, spectral scan (3 <= k <= 100000), Singer colourings, and Corollary 2B arithmetic.
- `code/independent_check_cycles_v1_1.py`: independent pure-Python verifier of record for Theorem 4.1 colourings, s=3j diagonal family (s=6,9,12), exhaustive backtracking (C5/C5 n=6, C6/C6 n=7,8, C6/C7 n=8), Step-1 sharpness witnesses R_5^*..R_9^*, long-cycle inequalities (5 <= s <= 3000), and C4 arithmetic at q=5,8.
- `code/verify_wild_matching_ramsey.{py,c}`: mirrored Python and C verifiers. Note: check `C01_K3_STABILITY_AND_BRIDGE` is vacuous (checks the algebraic identity over substituted bounds rather than computing an independent Ramsey number).
- `code/verify_wild_matching_cycles_v1_1.{py,c}`: mirrored Python and C cycle verifiers.
- `lean/WildMatchingRamseyExact.lean` and `lean/WildMatchingCyclesV11.lean`: Lean 4 core-library certificates (integer inequalities, finite graph facts, and F_2 obstructions only; no Ramsey upper bound or Chvatal-Erdos formalization). Lean was not re-executed on the packaging machine.
- `CHANGELOG.md`: version history.
- `SHA256SUMS`: SHA-256 checksums for all files in this archive.

Note: The SAT script referenced in the text for C6/C13, C6/C14, and diagonal C7/C8/C9 searches is not bundled in this archive.

## Reproduction
```bash
python3 -I -S -B -W error code/independent_check_wild_matching.py
python3 -I -S -B -W error code/independent_check_cycles_v1_1.py
```
Both scripts exit 0 with `RESULT ALL_OK`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25630507
