# Changelog

## 1.0.1 (2026-12-25)
- Removed non-public release-status wording from `RUN_RECORD.md`.
- Added complete self-contained definitions for `gamma(sigma)`, `y(sigma)`, `d_exact(sigma)`, `Q(sigma)`, `Q_{3^r}(sigma)`, the quartic Hensel congruence `F(x; sigma) = 0` solved by `hensel_S_mod`, `T_k`, `q_k`, residue-class split `(a,b,c)`, elementary symmetric block invariants `P_0(B)`, `S_1(B)`, `e_2(B)`, and quadratic defect `d_{21}`.
- Added independent quadratic Hensel lift of `y(sigma)` and verified `d_exact(sigma) = (y(sigma) - gamma(sigma))/27` against the `m <= 34` Catalan expansion on `0 <= k <= 119` modulo `3^101`, plus the explicit proof that `v_3(c_m) >= 3m - 3 >= 102 > 101` for `m >= 35` (`v_3(c_35) = 103`).
- Scoped all closure fractions (`64/64`, `62/62`, `60/60`, `58/58`, `56/56`) explicitly to the tested window `0 <= k <= 119`, and corrected Table 1's `Q_3(sigma)^34` window label from `[68,109]` to `[68,119]`.
- Added explicit low-degree polynomials `Q_3`, `Q_9`, `Q_81`, `v_3(q_k)` valuation growth (`v_3(q_5)=1`, `v_3(q_6)=3`, `v_3(q_9)=6`), and the algebraic Frobenius proof of the shift-negation law `a_{k+27} == 2 a_k (mod 3)` on `[68,82]` via `Q_3(sigma)^34 == sigma^54 (1 - sigma^27 - sigma^54) Q_3(sigma)^7 (mod 3)`.
- Updated Open Questions to the 4-part format incorporating verified next-layer facts (`Q_9^34` has 64 terms on `[68,137]` with `{83,92,93,94}` surviving in `[68,109]`; `Q_243^33` closes `{103,107}` at value `162` while `{92,110}` persist in `[66,119]`).
- Connected Zhao (2008) and Rosen (2013) directly to the `p`-adic harmonic sum defect `d_{21}`, expanded Acknowledgments, and added companion Zenodo citations (`25541856`, `25541641`, `25541205`, `25541485`, `25541657`).
- Upgraded the verifier to pure `fractions`/`sys` (removed `math`), expanded from 86 to **102/102** checks, added working `--skip-b`, `--negative`, `--mutate {1,2,3}` flags, and strict `rc=2` rejection for unknown CLI arguments.
- Wrapped CLI flags in monospace (`\texttt{...}`), added Concept DOI `10.5281/zenodo.25541696`, and added dual author URLs (`.com` and `.org`).

## 1.0.0 (2026-12-22)
- Initial release (`10.5281/zenodo.25541697`).
