# The Periodic Empty Mirror-Shell Lattice: Modular Wrap-Around Vaulting Across q = j p_L

**Identifier:** `SELF-W2-P01-OQ94`  
**Version:** `1.0.0`  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Date:** December 21, 2026

## Contents

- `paper/main.tex` — LaTeX manuscript (`10pt, a4paper`, `lmodern`, `xcolor`, `hyperref`).
- `paper/main.pdf` — Compiled 3-page PDF manuscript (sole PDF in package).
- `paper/fig_oq94.png` — 300 DPI two-panel figure showing the modular wrap-around sawtooth of `hi_q` and the trailing count ramp vaulting over `q = 2*p_L`.
- `verification/verify_self_w2_p01_oq94.py` — Standalone pure-integer verifier (`sys` only; zero float, zero division/modulo, zero `assert`).
- `SHA256SUMS.txt` — SHA-256 checksums for all package files.

## Verification

Run the verifier from the package root:

```bash
python3 -B verification/verify_self_w2_p01_oq94.py
python3 -B verification/verify_self_w2_p01_oq94.py --negative
```

Expected results:
- Normal mode: `459/459` (`STATUS: PASS`, exit code `0`) across `11` parameter families and `112` active instances crossing `q = p_L, 2p_L, 3p_L`.
- `--negative` control: `0/459` (`NEGATIVE_CONTROL: REJECTED_AS_EXPECTED`, exit code `1`).

## Acknowledgments and AI Tools

The author thanks the authors of the works cited here, whose results this paper builds on.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469385
