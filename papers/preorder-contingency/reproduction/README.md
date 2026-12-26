# Reflexive-Transitive (Preorder) Non-Contingency on Finite Kripke Frames

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
Web: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `preorder_contingency.tex` — LaTeX source manuscript
- `preorder_contingency.pdf` — Compiled manuscript PDF
- `verify_preorder_contingency.py` — Standalone pure-integer exhaustive verifier ($n \in \{1,2,3,4\}$, 66,066 frames + 3 negative controls)
- `CITATION.cff` — Citation metadata
- `LICENSE` — MIT License
- `SHA256SUMS` — Cryptographic checksums for all archive files

## Reproducibility
Run the deterministic verifier with Python 3 (standard library only):
```bash
python3 -I -B verify_preorder_contingency.py
python3 -I -B -O verify_preorder_contingency.py
```
Both runs produce byte-identical output and exit with status `0` (`TOTAL_FRAMES_VERIFIED=66066 ALL_CHECKS_PASS=True`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25313800
