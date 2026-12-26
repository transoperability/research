# Second Undecic Level at Modulus 3^35 (v1.0.1)

Preprint archive for the exact integer and rational certification of the generating function
`y(sigma) = (1 + sigma/2 + 54 Q(sigma))^(1/2)` at modulus `3^35 = 50,031,545,098,999,707`
(delta `3^32 = 1,853,020,188,851,841`).

## Contents

- `paper/main.tex` — LaTeX source (3-page A4 manuscript)
- `paper/main.pdf` — Compiled manuscript (zero Overfull/Underfull warnings)
- `paper/fig_undecic_3p35.pdf` — Two-panel vector figure
- `verification/verify_mod50031545098999707_undecic.py` — Read-only pure-stdlib dual-mode verifier (`58/58 PASS`)
- `CITATION.cff` — Citation metadata
- `CHANGELOG.md` — Release notes
- `RUN_RECORD.md` — Deterministic verification record
- `SHA256SUMS` — SHA-256 checksums

## Reproduction

```bash
python3 -I -B verification/verify_mod50031545098999707_undecic.py
python3 -I -B -O verification/verify_mod50031545098999707_undecic.py
```

Both modes produce identical stdout (`0`-byte diff) and exit with status `0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25510072
