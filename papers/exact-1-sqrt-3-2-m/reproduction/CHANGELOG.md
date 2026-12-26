# Changelog

## 1.0.0 (2026-12-16, revised)
- Clarified the exact distinction between the fixed-$\rho$ cancellation bound $c^*_{\mathrm{fixed}} = 301/18 \approx 16.7222$ and the true uniform-$\rho$ critical point $(c^*_{\mathrm{unif}}, d^*_{\mathrm{unif}}) = (307/18, -20/3) \approx (17.0556, -6.6667)$ across the Abstract, Theorem 1.2(3), Remark 1.3 (updating the uniform margin from $23/18 \approx 1.28$ to $17/18 \approx 0.94$ columns), Section 2, and Section 6.
- Added explicit pure-integer verification of the uniform-$\rho$ critical point $(307/18, -20/3)$ and the empty-interval obstruction $18 \cdot 17 - 307 = -1 < 0$ in `verify_additive_constant_even_wall.py`.

## 1.0.0-initial (2026-12-16)
- Initial release proving the uniform even-redundancy theorem $n_0(2m) \le \lfloor 2^m / \sqrt{3} \rfloor + 19$ for all $m \ge 1$.
- Established Depth-Offset $P_{\max} \le 3$ Collapse ($D = \lfloor n/4 \rfloor - 7$) and Exact Second-Order Floor-Remainder Cancellation ($(6c + 8d - 2\rho - 43) + 2(6c - 4d + \rho - 129) = 18c - 301$).
- Included standalone pure-integer verifier `verify_additive_constant_even_wall.py` certifying all 24 shifted polynomials for $m \ge 6$, finite base closure for $m \in \{1, 2, 3, 4, 5\}$, frontier comparison for $m \in [6, 20]$, and boundary sensitivity checks.
