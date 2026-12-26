# SELF-W2-P01-OQ92 (Version 1.0.1)

**Title:** The Small-Width Precursor Wave Law: Exact Mirror-Shell Classification at $w = 1$ and $w = 2$

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)  
**Sites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 21, 2026

## Contents

- `paper/main.tex` — LaTeX source (A4 paper, 10pt, `hyperref` metadata, zero warnings/overfulls).
- `paper/main.pdf` — Compiled 3-page manuscript (sole PDF in this archive).
- `paper/fig_oq92.png` — 300 DPI two-panel figure illustrating the sum-parity split at $w = 1$ and the precursor-to-plateau transition in $w$.
- `verification/verify_self_w2_p01_oq92.py` — Standalone pure-integer verifier (`sys` only; zero floats, zero division/modulo operators, zero `assert` statements).
- `SHA256SUMS.txt` — SHA-256 digests of all package files.

## Verification

```bash
python3 -B verification/verify_self_w2_p01_oq92.py
# Expected: 339/339 (STATUS: PASS, exit code 0)

python3 -B verification/verify_self_w2_p01_oq92.py --negative
# Expected: 0/339 (NEGATIVE_CONTROL: REJECTED_AS_EXPECTED, exit code 1)
```

## Main Result

Across $w = 2$ ($p_L \in \{7,\dots,12\}$) and $w = 1$ ($p_L \in \{9,\dots,13\}$), with $m_0 = p_L - (4 - w)$, sum parity $\sigma = (w + p_L) \bmod 2$, $q_{\min} = \lfloor (p_L - 3 + w)/2 \rfloor$, and $C(w, p_L) = (p_L - 1)w + 2$:

- The empty mirror shell $q = p_L$, single-interval contiguity, right endpoints, and shared ceiling/step increment $C(w, p_L)$ persist verbatim down to $w = 1$.
- Precursor separation starts earlier at $m_0 = p_L - 2$ ($w = 2$) and $m_0 = p_L - 3$ ($w = 1$), governed by sum parity $\sigma = (w + p_L) \bmod 2$ instead of $p_L \bmod 2$ alone.
- Total gap obeys $|G| = C(w, p_L)(m - m_0) + (p_L + 2 - w - \sigma)$ for all $m \ge m_0$.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25481478
