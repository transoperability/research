# Changelog

## Version 1.0.1 (2026-12-24)

- **Definitions & preliminaries**: Added explicit definitions of $\sigma$, the quartic Hensel factorization ($c_3, c_2, c_1, c_0$ and initial conditions $P(0)=20, R(0)=4, S(0)=6$), $\gamma(\sigma)$, $y(\sigma)$, $Q(\sigma)$, $P_0(B)$, $S_1(B)$, $e_2(B)$, $\Delta(B)$, $Q_a(\sigma)$, and $u_a$.
- **Direct square-root truncation check**: Replaced self-comparison against `build_d(35)` in the verifier with an independent square-root recurrence $y_{\mathrm{direct}}(\sigma)$ satisfying $y_{\mathrm{direct}}^2 \equiv A \pmod{3^{100}}$ and $27 \mid (y_{\mathrm{direct},k} - \gamma_k)$ for $0 \le k \le 119$, plus $27 \mid T_k$ for $2 \le k \le 120$ and $q_0 = q_1 = 0$.
- **Valuation attribution**: Removed the "Rosen-type" label from $v_3(\Delta(B_{21})) = 104 = 5 \cdot 21 - 1$, noting explicitly that Zhao (2008) and Rosen (2013) treat primes $p \ge 5$ outside this $p = 3$ setting.
- **Harmonic block defect checks**: Added explicit verifier check for $B_{20} = 3^{20} = 3486784401$ ($\Delta(B_{20}) \equiv 2 \cdot 3^{99} \pmod{3^{100}}$, $v_3 = 99$) alongside $B_{21} = 3^{21} = 10460353203$ ($\Delta(B_{21}) \equiv 0 \pmod{3^{100}}$, $v_3 = 104$). Removed unverified "first" wording.
- **Valuation typo fix**: Corrected Open Questions $c_{33}$ valuation from $v_3 = 96$ to $v_3 = 97$ ($3 \cdot 32 + v_3(C_{32}) = 96 + 1 = 97$), verified directly by exact integer computation.
- **Window scoping & layer comparison**: Scoped all closure counts (`64/64`, `62/62`, `60/60`, `58/58`) explicitly to the tested window $k \le 119$, and defined "adds zero new entries" as equality of nonzero supports modulo $a$ and modulo $a/3$.
- **CLI hardening**: Added `--negative` alias (maps to `--mutate 1`, exit code `1`) and strict exit code `2` on invalid arguments. Total verifier checks increased from `74/74` to `80/80` (`-I -B` vs `-I -B -O` byte-for-byte identical, stdout SHA-256 `2a7b2d503be16413f3d5f3dfecf2b1a77a1a8b8cd0538249e3f855e806fe9758`).
- **Metadata & formatting**: Updated release date to December 24, 2026, added both `www.transoperability.com` and `www.transoperability.org`, referenced Concept DOI `10.5281/zenodo.25542115` and prior release v1.0.0 `10.5281/zenodo.25542116`, and structured Open Questions in 4-part format (`Settled` / `Open` / `Decisive step` / `Start here`).

## Version 1.0.0 (2026-12-22)

- Initial release (`10.5281/zenodo.25542116`).
