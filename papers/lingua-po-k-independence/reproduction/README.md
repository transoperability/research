# Long singleton intersections of binary partially ordered languages

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  

## Contents

- `paper/main.pdf` — compiled manuscript (version `1.0.3`).
- `paper/main.tex` — LaTeX source.
- `inputs/REPORT.md` — scope of finite replay and hand proofs.
- `inputs/TARGET_NOTE.md` — comparison scope and benchmark note.
- `verification/verify_po_k_indep_20261202.py` — primary exact integer/bitmask verifier (16 checks).
- `verification/verify_s4_forced_transitions.py` — four-state mandatory-transition, substring-vs-suffix, omission-automaton, and extension-blocking verifier (7 checks).
- `witnesses/po_k_indep_witnesses_20261202.json` — witness record for \(s=2,\ldots,12\).
- `SHA256SUMS` — SHA-256 checksums for every non-checksum file in the bundle.

## Replay

Run from the unpacked archive root:

```bash
shasum -a 256 -c SHA256SUMS
python3 -I -B verification/verify_po_k_indep_20261202.py
python3 -I -B -O verification/verify_po_k_indep_20261202.py
python3 -I -B verification/verify_s4_forced_transitions.py
python3 -I -B -O verification/verify_s4_forced_transitions.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25225307
