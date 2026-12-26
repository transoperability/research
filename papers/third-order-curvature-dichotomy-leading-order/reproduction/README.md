# Third-Order Curvature Dichotomy, Leading-Order Cancellation, and Sign Alternation of Blow-Up Defect Ratios

**Author:** Henry Chan Jung (B2AGI · Transoperability)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Concept DOI:** 10.5281/zenodo.25460824  
**Version:** 1.0.0  
**License:** CC-BY-4.0

## Overview

For integers $d \ge 2$ and $a \ge 2$, let $W(d,a) = \binom{a+d-1}{a} - d$, $g_c(a) = W(c+1,a)/W(c,a)$, $h_c(a) = (a-1)/W(c,a)$, and $f_{d,c}(a) = W(d,a)/W(c,a)$ ($2 \le d < c$). Using the exact factorization $W(d,5) = \frac{1}{120} d(d-1)(d^3+11d^2+46d+96)$, this paper proves:

1. Exact closed-form negativity of $\Delta^3 g_c(2) = \Delta^3 h_c(2) = \Delta^3 f_{2,c}(2) < 0$ for all $c \ge 3$ (vanishing solely at $c=2$).
2. Sharp dichotomy for $\Delta^3 f_{d,c}(2)$: strictly negative for all $c > d$ when $d \in \{2,3,4\}$, yet strictly positive for all $c \ge 6$ on the adjacent pair $d = c-1$ (minimal witness $\Delta^3 f_{5,6}(2) = 1/4920$), with $\lim_{c \to \infty} c^2 \Delta^3 f_{c-k,c}(2) = 2k > 0$ for every fixed gap $k \ge 1$.
3. Failure of universal negativity at $a=3$, with minimal witness $\Delta^3 f_{10,11}(3) = 7/679745 > 0$.
4. Exact leading-order cancellation $\Delta^3(g_c + f_{c-1,c})(2) < 0$ for all $c \ge 3$, decaying as $-10/c^3$.
5. Exact rational verification of $(-1)^m \Delta^m h_c(a) > 0$ over $0 \le m \le 9$, $3 \le c \le 12$, $2 \le a \le 7$ (600 evaluations) and $h_3(2)$ through $m = 20$.

## Verification

Run the standalone pure-standard-library script in both strict modes:

```bash
python3 -I -S -B verify_h129.py
python3 -I -B -O verify_h129.py
```

Both produce identical output (`SUMMARY: 12/12 checks PASSED`) with zero assertions, zero floating-point operations, and no file writes.

## Files

- `main.pdf`: Compiled 4-page A4 manuscript.
- `main.tex`: LaTeX source.
- `verify_h129.py`: Pure-stdlib exact rational verifier.
- `CITATION.cff`: Machine-readable citation metadata.
- `README.md`: Package overview and reproduction instructions.
- `SHA256SUMS`: SHA-256 checksums for all package files.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25460824
