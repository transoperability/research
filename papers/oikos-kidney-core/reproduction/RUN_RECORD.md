# Run record — version 1.0.2, 18 December 2026

Clean-room verification of `oikos-kidney-core-1.0.2` (pure Python stdlib verifiers; `paper/main.pdf` unchanged from 16 December 2026):

| Step | Result | Scope / Notes | Last line |
| --- | --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 16/16 files verified | `16/16 OK` |
| `python3 -I -S -B verification/verify_core_exhaustive.py` | PASS | Pure-integer exhaustive check (`a=1..4`), `-I -S -B` vs `-I -B -O` `DIFF=0`, `stderr=0` | `d=7: NONEMPTY u=[5, 4, 4] m=[23, 24, 24]` |
| `python3 -I -S -B paper/verify_core_exhaustive.py` | PASS | Pure-integer exhaustive check (`a=1..4`), `-I -S -B` vs `-I -B -O` `DIFF=0`, `stderr=0` | `a=4 d=7: NONEMPTY {'u': [5, 4, 4], 'm': [23, 24, 24]}` |
| `python3 -I -S -B verification/verify_2_21_milp.py` | PASS | Pure-stdlib exact DP + primal-dual `Fraction` LP (`H_1, H_2`, `K_3..K_11`), `-I -S -B` vs `-I -B -O` `DIFF=0`, `stderr=0` | `Unrestricted LP ceiling (all K_3..K_11 incl zeros) = 2/15 (0.13333333; 2/21=0.09523810)` |
| `python3 -I -S -B paper/verify_2_21_milp.py` | PASS | Pure-stdlib exact DP + primal-dual `Fraction` LP (`H_1, H_2`, `K_3..K_11`), `-I -S -B` vs `-I -B -O` `DIFF=0`, `stderr=0` | `Parity relaxation: 2/15 (0.13333333; 2/21=0.09523810)` |
| `paper/main.pdf` | UNCHANGED | 10 pp. US Letter, `pdfTeX-1.40.24`, SHA-256 `6c8bca09418680fdabf5c5aa8086a24f0b5e3bc7779f059229138136ce8d2912` | `CreationDate: Tue Dec 15 18:36:28 2026 UTC` |

Archived v1.0.0/v1.0.1 runs (not re-executed in this sandbox):
- `lean verification/Kidney2_21.lean` (`certificates/oikos_lean.log`): `'kidney_2_21_empty' depends on axioms: [propext, Quot.sound]`

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25396363
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
