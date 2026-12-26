# Changelog

## 1.0.1 (21 December 2026)
- Corrected Figure 1(a) caption and legend label to state the exact bounded negativity interval $(-y^*, -L)$ with $y^* = \tfrac{1}{2}(-L + \sqrt{12b_3^2 - 3L^2}) = \sqrt{6} - \tfrac{1}{2} \approx 1.949$ when continuing the left-branch quartic formula below $-L$ (noting $P_{\mathrm{asym}}(-2) = 1/2 > 0$). All theorems, proofs, tables, panel (b), and verifier checks are unchanged.

## 1.0.0 (21 December 2026)

- Initial public-format release.
- Proved the global unpinned fourth-moment lower bound over all zero-mean measures on `[-L, inf)` (and `[-L, M]`) using piecewise-quartic dual polynomials in `{1, x_+, x_-, x^2}` with zero `x^3` coefficient.
- Characterized the `C^1` phase transition at `v = L*d` with second-derivative jump `+6L/d`.
- Added standalone Open Questions section, pure exact rational verifier (`verify_global_asym_min.py`), and 300 DPI PNG Figure 1 (`raw/make_fig1.py`).
