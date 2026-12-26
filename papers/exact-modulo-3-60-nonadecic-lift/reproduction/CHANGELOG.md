# Changelog

## 1.0.1 — 2026-12-24
- Added complete Definitions paragraph in Section 1: formal variable $\sigma$, quartic Hensel factorization defining $S(\sigma)$, $T_k$ representative range $\{0, \dots, 3^h - 1\}$ (verified divisible by $27$ for $2 \le k \le 120$), $Q(\sigma)$, $P_0, S_1, S_2, e_2, P_B^{\mathrm{direct}}, P_B^{\mathrm{quad}}$, base block ($m = 122$, $k \in \{366, 367, 368\}$), and twin repunit tower indices $k_1(m) = (3^{m+11}+1)/2 + 12395$, $k_2(m) = (3^{m+12}+1)/2 + 71444$.
- Cited the preceding $3^{59}$ level (`doi:10.5281/zenodo.25539731`), connected `\cite{gessel2016}` and `\cite{rosen2013}` in body and Acknowledgments, and noted that Rosen (2013) covers primes $p \ge 5$ rather than $p = 3$.
- Implemented built-in CLI mutation controls in the verifier (`--mutate {1|2|3}`, `--negative` alias, unknown argument exit `2`) and optional `--skip-b` fast path (48 checks; rejects `--mutate 3` with exit `2`).
- Explicitly scoped `eval_yk_fast` outputs (base block $y_{366..368}$ and 36 entries of Table 2) as evaluator outputs cross-checked against direct coefficients at $k = 70, 85, 119$ only.
- Fixed abstract wording ("upgraded" $\to$ "introduced at $3^{59}$, remains valid"), removed "identically" on $P_B^{\mathrm{direct}} \equiv P_B^{\mathrm{quad}} \pmod{3^{63}}$, removed "independently of $k$" in $q_k$, and accurately scoped the verifier description.
- Added Frobenius remark and verified the $(6, 6, 6)$ modulo-$3$ split of the $18$ multiples of $3$ in $Q_9(\sigma)^{19} \pmod{9}$.
- Restructured Open Questions into four parts (`Settled` / `Open` / `Decisive step` / `Start here`); updated author block with both `www.transoperability.com` and `www.transoperability.org`, Concept DOI `10.5281/zenodo.25541855`, and prior release `10.5281/zenodo.25541856`.
- Expanded `CITATION.cff` title to include full subtitle and bumped version to `1.0.1`.

## 1.0.0 — 2026-12-21
- Initial exact modulo $3^{60}$ nonadecic lift ($h - 3 = 57$, $M_D = 3^{57}$), published as `doi:10.5281/zenodo.25541856` (`RUN_RECORD` date: 2026-12-20; manuscript date: 2026-12-21).
- Recorded $c_{19} \equiv 348898422018240358142341014 \pmod{3^{57}}$ ($v_3 = 55$, $u_9 = u_{27} = 2$), $0/120$ nonadecic mismatches, and $50/120$ octadecic-only mismatches ($25$ core + $25$ lift).
- Characterized the $33$-term modulo-$9$ support of $Q_9(\sigma)^{19} \pmod{9}$ on $[38, 77]$ with exact $(11, 11, 11)$ equipartition.
- Verified block size $B = 3^{13} = 1{,}594{,}323$ stability through $M_{\mathrm{chk}} = 3^{63}$.
- Recorded twin repunit tower for $31 \le m \le 48$ (coincidence at $m = 47$ with $3^{59}$, vanishing at $m = 48$).
