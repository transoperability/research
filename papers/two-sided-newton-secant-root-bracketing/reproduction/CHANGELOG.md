# Changelog

## 1.0.0 (19 December 2026)
- Resolved concavity-direction subtlety on $P_{\mathrm{edge}}(R,d,v)=-4Rv^2+Bv+C$: proved that a single Newton step $v_{\mathrm{newt}}$ from $v_{\mathrm{sec}}$ lands strictly above $v_{\mathrm{edge}}$ with exact quadratic residual $-4R(P_{\mathrm{edge}}(v_{\mathrm{sec}})/P_{\mathrm{edge}}'(v_{\mathrm{sec}}))^2<0$.
- Constructed the two-sided Newton–Secant bracket $d^2<v_{\mathrm{sec}}<v_{\mathrm{rf}}<v_{\mathrm{edge}}<v_{\mathrm{newt}}<v_{\mathrm{2pt}}^R$ with exact chord residual $4R(v_{\mathrm{rf}}-v_{\mathrm{sec}})(v_{\mathrm{newt}}-v_{\mathrm{rf}})>0$.
- Replaced the conservative endpoint slope $8Rv-B$ with the chord-slope upper bound $\min(8Rv-B,\,4R(v+v_{\mathrm{newt}})-B)$, recovering 97.7%–98.7% of the exact irrational edge gap.
- Verified new witness `WIR_EDGE_DROP_60` lowering precision from $k=3$ to $k=2$, plus negative control `NEG_CTRL_EDGE_K1`.
