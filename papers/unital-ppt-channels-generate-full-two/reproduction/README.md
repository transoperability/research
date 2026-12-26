# Unital PPT Channels Generate the Full Two-Qubit State Space and Break the Separable Bound-Magic Ceiling

Assumption-change follow-up (`v1.0.1`, 21 December 2026) to `doi:10.5281/zenodo.24706046` (`doi:10.5281/zenodo.24978633`).

## Contents

- `paper/main.tex`, `paper/main.pdf`: 3-page US Letter manuscript.
- `evidence/verify.py`: Pure rational (`int`, `Fraction`, `ast`, `hashlib`) dual-mode verifier.
- `SHA256SUMS`: Cryptographic checksums for all archive files.

## Verification

```bash
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25398545

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25482459
