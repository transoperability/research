# Closing the Even-Drop Parity Gap at Constant Apéry Height Five: Zero-Gap Realization at Arbitrarily Small Multiplicity Ratios and a Height-Two Family at Drop Three

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0 | **DOI:** `10.5281/zenodo.25621308` | **License:** CC-BY-4.0

## Main Results (Exact Numbering Parity with Manuscript)

- **Definition 2.1 & Theorem 2.1** — Boundary-zero Kunz clearance, $-3$ wrap criterion, and run-cancellation principle for $m = k\mu + 3$ (odd $k \ge 1$, odd $\mu$) at center $C^* = 6m - 1$.
- **Definition 3.1 & Theorem 3.1** — Explicit zero-gap even-drop family $\mathcal{Z}_5^{\mathrm{even}}(k, B_q, K)$ achieving $d = 2q + 2 \ge 6$, $t(S) - e(S) = T^*(d) = 2q^2 - 1$, $h(S, m) = 5$, $\mu(S)/m < 1/k$, exact $k$-block invariance of $(e(S), t(S))$ for all odd $k \ge 3$, and infinite $K$-lifting.
- **Theorem 4.1** — Four-generator height-$2$ family $S_3(k) = \langle 9, 12, 9k - 2, 9k + 1 \rangle$ ($k \ge 2$, $m = 9k + 1 \in \operatorname{MinGen}(S_3(k))$) achieving $d = 3$, $e = 4$, $t = 5$, $t - e = 1 = T^*(3)$, $h = 2$, and $\mu(S)/m = 9/(9k + 1) < 1/k$, with closed-form Apéry set and pseudo-Frobenius set.
- **Corollary 4.2** — Unified exact zero-gap classification $T_{\max}^{\mathrm{mingen}, \le \alpha}(d) = T^*(d)$ at uniform Apéry height $\le 5$ for every $d \in \{0, 1, 3\} \cup \{d \in \mathbb{Z} : d \ge 5\}$ and every $\alpha \in (0, 1)$.

## Verification & Reproduction

Run the standalone pure-integer / `fractions.Fraction` verifier (zero floats, zero `assert`, Python standard library only):

```bash
python3 -I -B verify_evenzero.py --smoke
python3 -I -B verify_evenzero.py --full
python3 -I -B verify_evenzero.py --audit
python3 -I -B verify_evenzero.py --self-test
```

## Build Record

- **File:** `evenzero_1.0.0.pdf`
- **Compiler:** `pdflatex` (`pdfTeX-1.40.24`)
- **CreationDate:** `Mon Dec 21 07:51:23 2026 UTC`
- **Pages:** 11
- **Byte size:** 373821 bytes
- **SHA-256:** `04f58dc071fbc3cb3a778834af49a8e8d49889a665ac4af0b8c233a084764462`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621308
