# SELF-W2-P01-OQ48 (Version 1.0.1)

**Title:** Pure-Ray Rigidity, Arbitrary Redundant-Generator Clipping, and Mixed-Addition Immunity  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Links:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Prior DOI:** `10.5281/zenodo.25427969` (Version 1.0.0)  
**Version:** `1.0.1` (December 22, 2026)

## Revision Note (post-release review)

- Fixed Corollary 1, item 1: replaced the false equality $q_j(H) = \min Q_j$ with the exact relation $q_j(H) \le \min Q_j$ (noting that strict inequality requires a cross-generator coincidence $\ell g_j = q g_i$ with $i \neq j$, forcing $\ell > L_j$), so $\mathrm{lb}_S(g_j) = \min(L_j, \min Q_j - 1)$ remains valid; included the verified example $x=7, G_0=(2,3), Q_0=\{3\}, Q_1=\emptyset, H=(6)$ where $q_1(H)=2<\infty$ and $\mathrm{lb}_S=(2,1,0)$.
- Explicitly defined $M^*_{\mathrm{env}}(S; x)$ for the augmented presentation $S$ in Section 1.
- Added the one-line proof for the sharpness family $x=2q+1, G_0=(2,2q+3), h=2q$ in Corollary 1(3) and toned down evaluative/scope phrasing in Abstract, At a Glance, and Section 3.

## Package Contents

- `paper/main.pdf` — Typeset manuscript (US Letter).
- `paper/main.tex` — Complete LaTeX source.
- `verification/verify_self_w2_p01_oq48.py` — Pure-integer standard-library verifier (`import sys` only; zero floats, zero division or modulo operators, zero `assert` statements; dual-mode `-I -B` vs. `-I -B -O` and `--negative` control).
- `SHA256SUMS.txt` — SHA-256 digests of packaged files.

## Verification Summary

```bash
python3 -I -B verification/verify_self_w2_p01_oq48.py
python3 -I -B -O verification/verify_self_w2_p01_oq48.py
python3 -I -B verification/verify_self_w2_p01_oq48.py --negative
```

- Standard & optimized modes: `SUMMARY passed=8 failed=0` (byte-identical).
- Negative control (`--negative`): `SUMMARY passed=7 failed=1` (exit code `1`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25506011
