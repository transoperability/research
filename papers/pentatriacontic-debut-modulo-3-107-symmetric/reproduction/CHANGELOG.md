# Changelog

## Version 1.0.1 — 25 December 2026
- Unified the $Q_3(\sigma)^{35} \bmod 3$ window/gap reporting to $[70,119]$ ($26/50$ nonzero, support $[70,113]$, $24$ zero entries on $[70,119]$ with $18$ inside $[70,113]$), strengthened the Frobenius-cube doubling symmetry statement $a_{k+27} \equiv 2 a_k \pmod 3$ to all $70 \le k \le 92$ (zero entries included), and clarified denominator $120$ ($0 \le k \le 119$).
- Added full self-contained definitions in Section 1: quartic factorization and Newton–Hensel recurrence, $\rho(\sigma)$, $S(\sigma)$, $T_k$, $q_k$ ($27 \mid T_k$ for all $2 \le k \le 119$), $Q_M(\sigma)$, $a_k$, $\gamma(\sigma) = (1+\sigma/2)^{1/2}$, $y(\sigma) = \gamma(\sigma) + 27 d(\sigma)$, truncation error $E_{m_0}(\sigma)$, split by $k \bmod 3$, $u_{27}$, Catalan number $C_{m-1}$, $B_{22}$ engine objects ($P_0, S_1, e_2, d_{22}$, noting $v_3(d_{22}) = 109$ is read modulo $3^{112}$), and predecessor $M_D = 3^{103}$ truncation baseline ($0/120$ at $m \le 34$; $51/120$ split $(16,17,18)$ at $m \le 33$).
- Scoped Section 3 certification statement strictly to the 97 verifier checks and added the one-line proof $c_m \equiv 0 \pmod{3^{104}}$ for all $m \ge 36$ ($3m - 3 \ge 105$).
- Hardened verifier CLI to reject unknown flags, invalid `--mutate` values, missing values, and extra arguments with exit code `2` and a usage message on `stderr`.
- Added Hensel (1908) citation and explicit connection between Zhao (2008) / Rosen (2013) and $P_0, S_1, e_2$ (noting $v_3(d_{22})=109$ is not in either reference); aligned `RUN_RECORD.md` title with the manuscript; added `Hensel, Catalan, Wolstenholme` to PDF keywords; updated Table 1 header (`Split by k mod 3`), Figure 1 caption, and Open Questions 1 and 3; updated author block to include both `.com` and `.org` URLs and switched to standard hyperlinked DOI formatting.

## Version 1.0.0 — 22 December 2026
- Determined the pentatriacontic debut level ($m \le 35$) modulo $M_Y = 3^{107}$ ($M_D = 3^{104}$) on $0 \le k \le 119$ under the $B_{22} = 3^{22} = 31381059609$ harmonic block engine.
- Certified the symmetric $26/50$ twin-block emergence of $Q_3(\sigma)^{35} \bmod 3$ obeying $a_{k+27} \equiv 2 a_k \pmod 3$, the $36/120$ truncation debut at $m \le 34$, full $52/120$ closure at $m \le 33$, and frozen septuple closure across $m = 28$--$34$ ($406/406$).
