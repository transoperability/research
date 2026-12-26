# The Unified Mirror-Shell Theorem Across All Window Half-Widths: Precursor and Plateau Regimes with Empty Shell q = p_L

**Identifier:** `SELF-W2-P01-OQ93`  
**Version:** `1.0.0`  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Date:** December 21, 2026

## Contents

- `paper/main.tex` — LaTeX manuscript (`10pt, a4paper`, `lmodern`, `xcolor`, `hyperref`).
- `paper/main.pdf` — Compiled 4-page PDF manuscript (sole PDF in package).
- `paper/fig_oq93.png` — 300 DPI two-panel figure showing the unified onset phase boundary and universal ceiling $C(w,p_L) = (p_L - 1)w + 2$.
- `verification/verify_self_w2_p01_oq93.py` — Standalone pure-integer verifier (`sys` only; zero float, zero division/modulo, zero `assert`).
- `SHA256SUMS.txt` — SHA-256 checksums for all package files.

## Verification

Run the verifier from the package root:

```bash
python3 -B verification/verify_self_w2_p01_oq93.py
python3 -B verification/verify_self_w2_p01_oq93.py --negative
```

Expected results:
- Normal mode: `896/896` (`STATUS: PASS`, exit code `0`) across `40` parameter families and `214` active instances (`w in {1..7}`).
- `--negative` control: `0/896` (`NEGATIVE_CONTROL: REJECTED_AS_EXPECTED`, exit code `1`).

## Acknowledgments and AI Tools

The author thanks the authors of the works cited here, whose results this paper builds on.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469358
