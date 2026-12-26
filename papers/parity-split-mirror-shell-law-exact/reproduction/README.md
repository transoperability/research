# SELF-W2-P01-OQ91 (Version 1.0.0)

**Title:** The Parity-Split Mirror-Shell Law: Exact Classification Across Both Even and Odd Echo Levels and Window Half-Widths

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)  
**Sites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 20, 2026

## Contents

- `paper/main.tex` — LaTeX source (A4 paper, `hyperref` metadata, zero warnings/overfulls).
- `paper/main.pdf` — Compiled 4-page manuscript (sole PDF in this archive).
- `paper/fig_oq91.png` — 300 DPI two-panel figure illustrating the even-vs-odd mirror profile and the parity-split onset intercept.
- `verification/verify_self_w2_p01_oq91.py` — Standalone pure-integer verifier (`sys` only; zero floats, zero division/modulo operators, zero `assert` statements).
- `SHA256SUMS.txt` — SHA-256 digests of all package files.

## Verification

```bash
python3 -B verification/verify_self_w2_p01_oq91.py
# Expected: 750/750 (STATUS: PASS, exit code 0)

python3 -B verification/verify_self_w2_p01_oq91.py --negative
# Expected: 0/750 (NEGATIVE_CONTROL: REJECTED_AS_EXPECTED, exit code 1)
```

## Main Result

Across all four parity combinations of $w \in \{3,4,5,6,7\}$ and $p_L \in \{6,7,8,9,10,11\}$ ($p_L - 2 \le m \le p_L + 4$), with $\rho = p_L \bmod 2 \in \{0, 1\}$ and $k = (p_L - \rho)/2$:

- **Parity-universal:** empty mirror shell $q = p_L$, onset threshold $m = p_L - 1$, single-interval contiguity, right endpoints, shared ceiling $C(w, p_L) = (p_L - 1)w + 2$, and linear step increment $C(w, p_L)$.
- **Parity-split by $p_L \bmod 2$ only (never by $w \bmod 2$):** onset intercept $I(p_L) = 3p_L - 6 + 5\rho$ (exact shift $\Delta = 5$ between uniform even $(6,\dots,6)$ with $q=p_L-1$ empty and odd $(3,6,\dots,6,5)$), one-step delayed upper-block activation at even $p_L$, and lower-block offset $w+3$ (even) vs $3$ (odd).
- **Exact saturation:** $m_{\mathrm{sat}} = p_L - 2 + k$ when $\rho = 0$ and $w = 3$, and $p_L - 1 + k$ otherwise.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469299
