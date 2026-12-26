# Build and Verification Record

## Manuscript Build

- File: `schur_companion_stein_cone_1.0.0.pdf`
- Compiler: `pdflatex` (3 passes, zero warnings, zero overfull/underfull boxes)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Wed Dec 23 17:50:07 2026 UTC`
- Pages: 7
- Size: 357466 bytes
- SHA-256: `5a7a68a462757c12716c7fc7283988e0181f22b94d9d9b7692d858e86e1c8b7a`

## Exact Rational Verification

- Script: `scripts/verify_schur_stein_cone.py`
- SHA-256: `2f6ed2f4202398d5460e71922c8be632aa35607d2467491ca69fcae436e28dc0`
- Modes tested: `python3 -I -S -B -W error` and `python3 -O -I -S -B -W error`
- Byte-identical stdout across standard and `-O` modes: YES
- Negative control (`--negative`): exit code `2` (4/4 perturbed traps rejected)

### Verifier Output

```text
CHECK1_K2_EXACT: PASS | grid=81 in_K2=20 Q4_factor=-1/2 X12_sep=-26/135
CHECK2_DEADBEAT_N2_5: PASS | dims=[2, 3, 4, 5] all_X12=-1
CHECK3_K3_INTERIOR: PASS | witness=(1/2,6/5,1) all_3_dual_pairs_strictly_PD
CHECK4_K3_GRID_553: PASS | grid=553 in_K3=36 on_a1_eq_1=16 nullvec_exact=16/16 mismatches=0
OVERALL: PASS (4/4 exact rational checks)
```

## Source File Checksums

- `main.tex`: `7c0162165cb6592c4eaafdbfefec9f393c85063d1bd12944cf733572e9ca4431`
- `CITATION.cff`: `6d0e65a55d4d2c356f0b90bc724f65a66808c15f8b8c7911081eb481f1d239a8`
- `scripts/verify_schur_stein_cone.py`: `2f6ed2f4202398d5460e71922c8be632aa35607d2467491ca69fcae436e28dc0`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25578996
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
