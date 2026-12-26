# The Hexatriacontic Second Level Modulo $3^{111}$

Finite exact certification at $M_Y = 3^{111}$ ($M_D = 3^{108}$) on $0 \le k \le 119$:
- Direct signed expansion $d_k = ((y_k - \gamma_k)\bmod 3^{111})/27 \equiv \sum_{m=1}^{36} c_m Q^m \gamma^{1-2m} \pmod{3^{108}}$ gives `0/120` mismatches at $m_{\max}=36$, `48/120` at $m_{\max}=35$, and `50/120` at $m_{\max}=34$.
- Bare layer $Q_9(\sigma)^{36} \pmod{9}$ has `10/48` nonzero entries on $[72,119]$ (all $k\equiv 0\pmod 3$), with shift-$27$ negation holding on four pairs and breaking at $90\to 117$ ($2\to 1$).
- Carried-over engine $B_{23} = 3^{23}$ satisfies $v_3(d_{23}) = 114$ (leading digit $2\pmod 3$).

## Reproduce Verification
```bash
python3 -I -B verification/verify_mod91297581665113611259115979754590511595360241199911147_hexatriacontic.py
python3 -I -B -O verification/verify_mod91297581665113611259115979754590511595360241199911147_hexatriacontic.py
```
Expected: `PASSED=83 FAILED=0`, `VERIFY_STATUS=PASS`, dual-mode (`-O`) zero-byte diff, stdout SHA-256 `9d2d1f566b1ae5137892749778f81d26644cf910e5c8b5306e3340460f854ee2`.
Negative-control mutants `--mutate 1`, `--mutate 2`, `--mutate 3` exit `1`; unknown CLI arguments exit `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25543078 (previous v1.0.0: https://doi.org/10.5281/zenodo.25543079)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612893
