# Equality in the minimum-size bound for linear universal hashing

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Institutional URLs: https://www.transoperability.com/ · https://www.transoperability.org/  
Zenodo record: https://doi.org/10.5281/zenodo.24985527  
Version: 1.0.2 (base version 1.0.1)

## Contents

- `paper/main.pdf` — compiled manuscript (7 pages).
- `paper/main.tex` — LaTeX source (general finite fields $\mathbb{F}_r$, $n=2m$ rigidity phase transition, MRD bijection, and non-additive Hall nearfield family over $\mathbb{F}_3$).
- `DISCOVERY.md` — concise summary of main theorems.
- `GIANTS.md` — primary source list.
- `RUN_RECORD.md` — fresh-unpack verification record.
- `verification/verify.py` — baseline binary verifier (byte-identical to v1.0.1).
- `verification/verify_general_field_and_mrd.py` — standalone exact integer verifier for Theorems 1–3 and Example 1.

## Replay

Run from this unpacked root directory:

```bash
shasum -a 256 -c SHA256SUMS
python3 -I -B verification/verify.py
python3 -I -B verification/verify_general_field_and_mrd.py
python3 -I -B -O verification/verify_general_field_and_mrd.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25226311
