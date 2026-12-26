# SELF-25469537-WR0-WL34 (Version 1.0.1)

**Title:** Periodic and Resonant Anti-Canonical Gap Laws on the Left-Only Boundary ($w_L \in \{3, 4\}$, $w_R = 0$)
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
**Related DOI:** 10.5281/zenodo.25469537

## Summary
Certifies exact piecewise closed-form laws for the Apéry-representative anti-canonical-gap slice $\mathcal{G}_I(S)$ on the left-only boundary family $S = \langle e, x - w_L, \dots, x \rangle$ ($w_R = 0$, $d = 2 + w_L m$, $x = p_L d + 2$, $e = x - d$) at $w_L = 3$ and $w_L = 4$ across $p_L \in \{5, 6, 7, 8, 9\}$:
- **`G1_wL4_exact_period_2pL_minus_1` (`165/165`):** purely periodic from $m = 1$, with exact period $T_4(p_L) = 2p_L - 1$ with no resonant spikes.
- **`G2_wL3_resonant_spike` (`15/15`):** singleton-shell spikes ($\max_q |\mathcal{G}_{I,q}(S)| = 1$) at $m = 2p_L + k(3p_L - 1)$ with $|\mathcal{G}_I(S)| = 2p_L - 4 + k(3p_L - 3)$.
- **`G3_wL3_off_resonance_period_3pL_minus_1` (`285/285`):** $k$-independent off-resonance cycle of quasi-period $T_3(p_L) = 3p_L - 1$.

## Reproducing the Verification
```bash
python3 -I -B verification/verify_self_25469537_wr0_wl34.py
python3 -I -B -O verification/verify_self_25469537_wr0_wl34.py
python3 -I -B verification/verify_self_25469537_wr0_wl34.py --negative
```
Expected result: `465/465` (`STATUS: PASS`, exit `0`) in both standard and optimized modes with identical output; `0/465` (`NEGATIVE_CONTROL: REJECTED_AS_EXPECTED`, exit `1`) with `--negative`.

## Contents
- `paper/main.tex` — LaTeX manuscript source
- `paper/main.pdf` — compiled PDF (Version 1.0.1)
- `paper/figures/fig_wl34_laws.png` — 300 DPI comparison figure ($p_L = 6$)
- `verification/verify_self_25469537_wr0_wl34.py` — strict pure-integer verifier (`sys`-only)
- `README.md`, `RUN_RECORD.txt`, `SHA256SUMS.txt`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547370
