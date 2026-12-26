# Simultaneous Coincidence Times, CRT Obstructions, and Single-Run Inverse Recovery for k-Pointer Finite-State Strides (v1.0.2)

Pure-integer verification and manuscript archive for the k-pointer follow-up to the finite-state stride baseline (`doi:10.5281/zenodo.24900518`, baseline v1.0.1 `doi:10.5281/zenodo.24984533`; Concept DOI `10.5281/zenodo.25288972`; previous version v1.0.1 `doi:10.5281/zenodo.25547726`).

## Contents

- `paper/main.tex`: LaTeX manuscript
- `paper/main.pdf`: Compiled PDF
- `verification/verify_kpointer_stride.py`: Pure-integer Python verifier with negative controls
- `CITATION.cff`: Citation metadata
- `CHANGELOG.md`: Revision history
- `SHA256SUMS`: SHA-256 manifest

## Replay

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_kpointer_stride.py
python3 -I -B -O verification/verify_kpointer_stride.py
python3 -I -B verification/verify_kpointer_stride.py --negative # expected exit code 2
```

## Verification Scope

The coincidence schedule is checked exhaustively on all 1,114 pointed transition systems of order `n <= 4` (22,280 shifted 3-pointer schedules, including 4,480 empty schedules) and a synthetic `mu = 4` transient-crossing witness. The verifier also checks the `(1,3,4)` inverse-recovery formula for `lambda <= 4`, the non-coprime shortcut for `mu = 0, lambda >= 2, k in {2,3,4}`, a bounded CRT-minimality check (`lambda in {1,2}, a_3 < 9, mu = 0`) plus the `lambda = 3` witness, and two built-in negative controls (`negative_control=2`). The cost-optimality statement of Theorem 2(2) and the general-`k` statements rest on the analytic proofs.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612943
