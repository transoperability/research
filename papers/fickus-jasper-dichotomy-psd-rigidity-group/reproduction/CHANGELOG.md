# Changelog

## 1.0.2 (January 1, 2027)
Post-release review delta from 1.0.2:
- Scope limits and open questions (3): Cited Lemma 2.3 of `arXiv:2612.40311v1` to record that `T_{q+1}-GDD((q-1)^{q+1})` exist whenever `k-1 = q = 2^alpha` (power of two), and narrowed the open converse to odd `k` with `k-1` not a power of two and an affine plane of order `k-1` not excluded (first case `k=13`, order `12`).
- Standardized the `Use of AI tools.` paragraph immediately before References to the canonical `\paragraph{Use of AI tools.}` form.
- Refreshed PDF (`tk-gdd-etf-rigidity-1.0.2.pdf`), `README.md`, `MANIFEST.json`, and `SHA256SUMS`.

## 1.0.2 (2026-12-31)
Revised following post-release review:
- Theorem 3 (Sustik-Tropp real-ETF characterization): restricted the `k = 3 (mod 4)` and `u = 3 (mod 4)` equivalence to odd `k`, and stated that for even `k` the integrality conditions hold for every admissible odd `u` (with `(k,u) = (4,3)` giving the parameters of real `ETF(6,16)`).
- Theorem 3 & Open question (2): updated real-ETF existence in the `k = 3 (mod 4)`, `u = 3 (mod 8)` (`u >= 11`) region to "open in general", noting `(k,u) = (3,19)` is settled positively via the Naimark complement of a known real `ETF(77,210)` from a strongly regular graph (Fickus and Mixon, `arXiv:1504.00253`).
- References: added Fickus and Mixon (`arXiv:1504.00253`, 2015).
- Companion archival Lean script header and namespace identifiers sanitized to remove internal tracking labels; Python and C99 verifiers unchanged (byte-identical to 1.0.1).

## 1.0.1 (2026-12-31)
Revised following post-release review:
- Theorem 3 & Key idea: corrected Hadamard condition to sufficient (not necessary) for Construction 2.1; clarified open real-ETF status for `k = 3 (mod 4)`, `u = 3 (mod 8)`, `u >= 11` and parameter-only examples.
- Theorem 1, Theorem 2 & Key idea: separated parameter admissibility from design/ETF existence; clarified `u = 15` at `k = 7` as smallest admissible `u` not excluded by the obstruction.
- Zhang-Cao family classification: fixed `alpha >= 1` (`alpha = 1, k = 3` outside Conjecture 5.1), `(iii) m > 1`, `(iv) q+1` prime power, and `Thm 1.2 u > 1`.
- Added self-contained definitions and Conjecture 5.1 statement, plus full proofs for Theorems 1-4 (including unique admissible `K_-` hit `(7,15)`, CRT density proof, Welch factorization, PSD bound, and admissibility requirement for ST characterization).
- Explicitly defined the §3 lifting model inside Theorem 4 (`A`, `c_1 = r+1`, `B_i`, `d_0`, `b=rs`, `s=1+t(k-1)`, `r=1+tk`, and scope exclusions).
- Scoped Table 1 caption and rows to finite-range exact integer checks; expanded Open Questions and References; updated canonical AI disclosure sentence and version date.
- Companion verifier scripts unchanged (byte-identical to 1.0.0).

## 1.0.0 (2026-12-31)
- Initial release.
