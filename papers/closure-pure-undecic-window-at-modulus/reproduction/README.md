# Closure of the Pure-Undecic Window at Modulus 3^36

Preprint archive for the exact integer and rational certification of the generating function
`y(sigma) = (1 + sigma/2 + 54 Q(sigma))^(1/2)` at modulus `3^36 = 150,094,635,296,999,121`
(delta `3^33 = 5,559,060,566,555,523`).

## Contents

- `paper/main.tex` — LaTeX source (3-page A4 manuscript)
- `paper/main.pdf` — Compiled manuscript (zero Overfull/Underfull warnings)
- `paper/fig_undecic_3p36.pdf` — Two-panel vector figure
- `verification/verify_mod150094635296999121_undecic.py` — Read-only pure-stdlib dual-mode verifier (`55/55 PASS`)
- `CITATION.cff` — Citation metadata
- `CHANGELOG.md` — Release notes
- `RUN_RECORD.md` — Deterministic verification record
- `SHA256SUMS` — SHA-256 checksums

## Reproduction

```bash
python3 -I -B verification/verify_mod150094635296999121_undecic.py
python3 -I -B -O verification/verify_mod150094635296999121_undecic.py
```

Both modes produce identical stdout (`0`-byte diff) and exit with status `0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25433043
