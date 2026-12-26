# Compact Profile Switching in $C_4$-Free Graphs: Exact Degree-10 Certificates on $G_{11,12}$ ($c=7$) and the Sharp Single-Hub Floor $(c_{\min}^{(1)}, n_{\min}^{(1)})=(10,14)$

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Concept DOI Builds on:** https://doi.org/10.5281/zenodo.24763403
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, C4-free graphs, profile switching, defect ratio unimodality, shifted-polynomial certificates, bicyclic graphs, leaf-color ambiguity

## Contents

- `main.tex` — LaTeX source for the 3-page A4 manuscript
- `main.pdf` — Compiled PDF
- `verify_h120.py` — Pure-integer and `fractions.Fraction` dual-mode verifier (0 floating-point calls, 0 runtime-abort checks)
- `CITATION.cff` — Machine-readable citation metadata
- `SHA256SUMS` — SHA-256 digests of the package files

## Verification

Run the verifier in either isolated mode:

```bash
python3 -I -S -B verify_h120.py
python3 -I -B -O verify_h120.py
```

Both produce byte-identical output ending with `checks=416 errors=0 STATUS=PASS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25449551
