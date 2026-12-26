# Floor-Protected Tullock Procurement Contests (v1.0.5)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)  
Website: https://www.transoperability.com/ · https://www.transoperability.org/  
Date: December 25, 2026  
Version: 1.0.5  
Concept DOI: https://doi.org/10.5281/zenodo.25584582  
Previous public release (v1.0.4): https://doi.org/10.5281/zenodo.25617142

## Contents
- `paper/main.pdf`, `paper/main.tex` — Manuscript analyzing Garimidi, Neuder, and Roughgarden (arXiv:2603.27779v1; FC 2026, LNCS 16562, pp. 269–286, Section 6) under a protocol-known cost ceiling `B_0 > 0`.
- `verification/verify_roughgarden_2603_27779_sybil_expost_safe.py` — Zero-dependency pure-integer Python verifier (dual-mode `-I -S -B -W error` vs `-O -W error`; `TOTAL=1435`, `FNV1A_64=d3fc8c554e9f3ef3`).
- `verification/verify_roughgarden_2603_27779_sybil_expost_safe.c` — ISO C99 verifier matching Python byte-for-byte (`-O3 -Wall -Wextra -Werror` vs `-O0`).
- `verification/check_independent_sybil_procurement.py` — Independent `fractions.Fraction` checker (9/9 checks pass, mutations `1|2|3` rejected with exit 1, unknown CLI flags rejected with exit 2).
- `lean/roughgarden_2603_27779_sybil_expost_safe_proof.lean` — Companion Lean 4 file covering cleared-denominator integer algebra and rational witnesses only (no game, PNE, limits, or general existence/uniqueness; `thm06` integer `gamma >= 1` only, `thm09` `k = s^2`). Not re-executed in the packaging sandbox because no Lean compiler is installed there.
- `CHANGELOG.md` — Revision history.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all files in this archive.

## Reproduction
```bash
python3 -I -S -B -W error verification/verify_roughgarden_2603_27779_sybil_expost_safe.py
python3 -I -S -B -W error verification/check_independent_sybil_procurement.py
python3 -I -S -B verification/check_independent_sybil_procurement.py --mutation 1
cc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_roughgarden_2603_27779_sybil_expost_safe.c -o /tmp/verify_fpt && /tmp/verify_fpt
sha256sum -c SHA256SUMS
```

Prior public release archive (v1.0.4): https://doi.org/10.5281/zenodo.25617142

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25631753
