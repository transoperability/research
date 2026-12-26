# Changelog

## 1.0.1 (21 December 2026)
- Corrected two formulas inside the proof of Theorem 1: (1) replaced $b|_{v=v_L} = \frac{Ld(L-d)}{2L-d}$ with $b|_{v=v_L} = \frac{Ld}{2L-d} > 0$ and $M - b|_{v=v_L} = \frac{D}{2L-d} > 0$ (and the symmetric $a|_{v=v_R} = \frac{Md}{2M-d}$), and (2) removed the spurious factor $\frac{d}{2L}$ from the closed form for $p_b$, giving $p_b = \frac{D}{2L(M-b)} = \frac{D^2}{2L(DM - 2L(v_{\mathrm{hi}}-v))}$. Both theorems, Table 1, Figure 1, and `verify_double_pinned_asym.py` are unchanged.

## 1.0.0 (21 December 2026)
- Classified the two canonical double-pinned three-point laws mu_+ on {-L, b, M} and mu_- on {-L, -a, M} for asymmetric bounded supports [-L, M] (0 < L < M).
- Proved the linear interior-atom trajectories b = 2L(v_hi - v)/D, a = 2M(v_hi - v)/D, the universal aspect-ratio lock b/a = L/M, and exact feasibility windows (v_L, v_hi) and (v_R, v_hi).
- Proved the completely factored fourth-moment difference E_+[X^4] - E_-[X^4] = -4(M^2 - L^2)(LM - v)(v_hi - v)(LM - d(L+M) + v)/D^2 < 0 on the entire joint window v_R < v < v_hi.
- Stored Figure 1 as 300 DPI PNG so the main manuscript PDF is the sole PDF in the archive.
- Added pure stdlib exact rational verifier (`verify_double_pinned_asym.py`) and deterministic figure script (`raw/make_fig1.py`).
