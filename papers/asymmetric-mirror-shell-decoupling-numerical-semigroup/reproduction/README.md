# Asymmetric Mirror-Shell Decoupling in Numerical Semigroup Trace Gaps (Version 1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
ORCID: https://orcid.org/0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  

## Summary
For $S = \langle x - w_L, \dots, x + w_R \rangle$ with $w_L > w_R \ge 1$, $W = w_L + w_R$, $d = 2 - w_R + Wm$, $x = p_L d + 2$, and $e = x - d$, the trace-gap shell decomposition $\mathcal{G}(S) = \operatorname{tr}(K(S)) \setminus C(S)$ decouples into separate parameter roles:

- **Ceiling and slope ($w_L$ alone):** $C(w_L, p_L) = (p_L - 1)w_L + 2$.
- **Ramp step ($W$ alone):** lower and upper ramp increments equal $W = w_L + w_R$.
- **Endpoint steps (split by side):** lower right endpoints descend by $d + w_R$; upper right endpoints ascend by $d - w_L$ while vaulting periodically across empty mirror shells $q = j p_L$ ($j \ge 1$).
- **Trailing base and upper shell count:** $\ell_0 = (C \bmod W) + 1$, $b = 2\ell_0 - 1$, and $s_{\max} = m - 2p_L + 2L$.

## Contents
- `paper/main.tex` — LaTeX source (`10pt,a4paper`, `lmodern`, `microtype`, `xcolor`, `hyperref`).
- `paper/main.pdf` — Compiled 4-page A4 manuscript (sole PDF in package).
- `paper/fig_oq95.png` — 300 DPI two-panel figure illustrating decoupled ceiling/slope scaling and vaulted shell profiles at fixed $W = 5$.
- `verification/verify_self_w2_p01_oq95.py` — Pure-integer, division-free, modulo-free, float-free verifier (`sys` only).
- `SHA256SUMS.txt` — SHA-256 digests of all package files.

## Reproduction
```bash
python3 verification/verify_self_w2_p01_oq95.py
# Expected: 264/264 PASS, exit code 0

python3 verification/verify_self_w2_p01_oq95.py --negative
# Expected: 0/264, NEGATIVE_CONTROL: REJECTED_AS_EXPECTED, exit code 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25470046
