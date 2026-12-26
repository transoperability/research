# Changelog

## 1.0.0 (19 December 2026)
- Applied one rational Heron (Newton) step to the AM–GM upper bound $S_{\mathrm{lin}}$, proving $S_{\mathrm{her}}(R,d,v)=R^2(x^2+6x+1)/(4(x+1))$ for $x=D_{\mathrm{ir}}/R^4$ satisfies the exact quartic residual identity $S_{\mathrm{her}}^2-D_{\mathrm{ir}}=(D_{\mathrm{ir}}-R^4)^4/(64R^8 S_{\mathrm{lin}}^2)\ge 0$.
- Proved strict global dominance $\sqrt{D_{\mathrm{ir}}}\le S_{\mathrm{her}}\le S_{\mathrm{lin}}$ and sharp peak bound $S_{\mathrm{her}}(R,d,v)/R^2\le 1193/945$ (relative error 0.036%, 75.6x tighter than $S_{\mathrm{lin}}$).
- Combined $S_{\mathrm{her}}$ with the two-sided Newton–Secant bracket $(v_{\mathrm{rf}}, v_{\mathrm{newt}})$ to recover 99.965%–99.990% of the exact irrational edge gap and 99.985%–100.000% of the exact kink-contact gap.
- Verified witness `WIR_HER_DROP_61` lowering precision from $k=3$ to $k=2$, plus negative control `NEG_CTRL_HER_K1`.

## 1.0.0 (19 December 2026 — Revision)
- Fixed Section 1 sentence after eq. (1): removed false equality `s_edge = (2R-d)v_edge/R` and replaced with `s_edge := sqrt(D_ir(R,d,v_edge))` plus the exact closed form `((2R-d)sqrt(R^2+6Rd+d^2)-d(R+d))/2`.
- Clarified Theorem 1(3) peak `(u,v) = (1/3, d^2)` lies on the enlarged closed domain `[d^2, v_2pt^R]`.
- Added the explicit left-support contact guard `a < L` (`S_L > 0` and `D_ir < S_L^2`) when assuming a certified `INT_RIGHT` branch.
