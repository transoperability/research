# A rank-one binary pair, its continuous fiber, and a four-vertex census for observational universal identifiability

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Base Zenodo record: https://doi.org/10.5281/zenodo.24976234

## Contents

- `paper/main.pdf` — compiled paper (Version 1.0.3, 15 December 2026).
- `paper/main.tex` — LaTeX source.
- `certificates/uid_minimal_proof.md` — argument summary.
- `witnesses/uid_minimal_witnesses.json` — witness and four-vertex ADMG census data.
- `verification/verify_uid_minimal.py` — exact rational verifier for the binary pair and ADMG census (unchanged from 1.0.2).
- `verification/verify_continuous_family.py` — exact rational verifier for Proposition 2 (uniform continuous family, general positive-C nullspace fiber, boundary/coupled-leaf checks, and multi-state leaf remark).
- `SHA256SUMS` — SHA-256 digests for all files in the archive (excluding `SHA256SUMS` itself).
- `RUN_RECORD.md` — fresh-unpack replay record.

## Replay

Run from this unpacked folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_uid_minimal.py --all
python3 -I -B verification/verify_continuous_family.py
python3 -I -B -O verification/verify_continuous_family.py
```

This archive accompanies version 1.0.3 of the paper, https://doi.org/10.5281/zenodo.25216995.
