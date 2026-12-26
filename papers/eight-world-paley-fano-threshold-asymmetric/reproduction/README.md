# The Eight-World Paley–Fano Threshold for Asymmetric-Kernel Depth-1 Collapse

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.0` (15 December 2026)
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, non-contingency logic, asymmetric kernel, Paley tournament, Fano plane, Property B, Kripke frames

## Contents

- `paper/main.pdf`, `paper/main.tex` — manuscript proving the exact eight-world separation threshold for $\Delta^{\succ,2} p \to \Delta^{\succ} p$ versus $\Delta^{\succ} p$, universal non-fork necessity via first-moment 2-coloring, unique minimal realization by the sink-coned Paley tournament $\widehat{\mathrm{QR}}_7$, and exact labeled Kripke-frame fiber counts (`1,920` oriented graphs, `491,520` Kripke frames).
- `verification/verify_paley_fano_threshold.py` — standalone pure-stdlib exact-integer verifier (zero floats, zero asserts, built-in AST self-audit; 0-byte diff between `-I -B` and `-I -B -O`).
- `SHA256SUMS`, `RUN_RECORD.md`, `CITATION.cff` — integrity manifest and release metadata.

## Replay

Run from this directory:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_paley_fano_threshold.py
python3 -I -B -O verification/verify_paley_fano_threshold.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25289287
