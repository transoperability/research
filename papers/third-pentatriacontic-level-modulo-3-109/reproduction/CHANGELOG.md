# Changelog

## 1.0.1 (2026-12-25)
- Added complete self-contained definitions in Section 1: explicit quartic polynomial and Hensel factorization producing $S(t)$, explicit definition of $Q_{27}(\sigma) = Q(\sigma) \bmod 27$, explicit binomial series $\gamma_m(\sigma) = (1 + \sigma/2)^{(1-2m)/2} \pmod{M_D}$ and unsigned truncation error series $E_{m_{\max}}(\sigma)$, and full block-lifting algorithm description prior to Theorem 1 (noting invariance across $r_{\mathrm{start}} \in \{8,10,11,12\}$).
- Clarified representative and modulus conventions: least nonnegative representatives modulo $3^{109}$ and $3^{106}$, $v_3 = \infty$ denoting vanishing modulo the respective modulus, and direct verification that $27 \mid T_k$ for all $2 \le k \le 119$ (and $k = 120$).
- Tightened verifier CLI validation: accepts only `--mutate {1,2,3}` (or alias `--negative {1,2,3}`), exiting `1`; any invalid argument prints usage to `stderr` and exits `2`.
- Clarified literature scope: `Zhao2008` and `Rosen2013` are cited solely as classical background on Bernoulli-number appearances; no result is quoted from them.
- Clarified frozen-layer residual moduli $3^{107 - v_3(c_m)}$, the definition of "new entry", unit residue notation $u_{27}(c_{35}) = 7$, and prior-level context labeling for the $5r - 1$ pattern ($B_{20}, B_{21}$).
- Updated author URLs, version/date line, PDF metadata, and concept DOI link. Recompiled cleanly to 4 pages with zero LaTeX errors, warnings, undefined references, or overfull boxes.

## 1.0.0 (2026-12-22)
- Initial release establishing the third pentatriacontic level modulo $3^{109}$ ($M_D = 3^{106}$, range $0 \le k \le 119$).
- Certified the final defect-free ceiling of the $B_{22}$ engine at $3^{109}$ with exact valuation $v_3(d_{22}) = 109$ and first defect $2 \cdot 3^{109} \pmod{3^{110}}$.
- Certified the $8$-entry $v_3 = 2$ lift of $Q_{27}(\sigma)^{35} \pmod{27}$ from $40/50$ to $48/50$ on $[70, 119]$, leaving only the twin gap $\{77, 96\}$.
- Certified frozen septuple closure across $m = 28, \dots, 34$ ($406/406$) and the $m_{\max} = 34$ truncation lift to $48/120$.
- Explicitly documented the unsigned $c_m$ magnitude convention matching the verifier.
- Included pure-stdlib read-only verifier passing `83/83` checks under dual-mode execution.
