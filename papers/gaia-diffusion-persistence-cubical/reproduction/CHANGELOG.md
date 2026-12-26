# Changelog

## 1.0.2 — 2026-12-17
- Fixed Abstract and Section 4 orientation/hypothesis wording: replaced `3x5` with `5x3` (matching Table 1 / Proposition `prop:uniform-table1` where `m >= k` and `5x3` has `gcd(5,3)=1` with each side divisible by a prime in `{2,3,5}`).
- Renamed Section 7 heading to `\section{Open questions}` while preserving all content.
- Updated `paper/main.tex` Appendix A version/script-count references (`1.0.2`, `three Python~3 scripts`) and `RUN_RECORD.md` build VM label (`1.0.2 build VM`).

## 1.0.2-rc3 — 2026-12-15
- Added `https://www.transoperability.com/` before `https://www.transoperability.org/` on Page 1.
- Refactored `verification/verify_cubical_persistence_20261203.py` to pure integer/rational division-free arithmetic (zero `/` and `//=` operators).

## 1.0.2-rc2 — 2026-12-14
- Refined the converse proof of `thm:corner-iff` by explicitly choosing two distinct product modes $u_{a_1}^{(m)}\otimes u_{b_1}^{(k)}$ and $u_{a_2}^{(m)}\otimes u_{b_2}^{(k)}$ so positive corner entries are guaranteed.
- Added Lemma `lem:sparse-cyclotomic` (sparse cyclotomic linear independence for primes $\ge 7$) and Theorem `thm:coprime-rough` (coprime cyclotomic support separation: for $\gcd(m,30)=1$ or $\gcd(k,30)=1$, $L_0$ has simple spectrum if and only if $\gcd(m,k)=1$), plus the exact local-fibre dimension $mk-D$ on the strictly coordinatewise increasing cone.
- Added pure-integer cyclotomic verifier `verification/verify_cyclotomic_simple_spectrum.py` (274 finite checks + 2 negative controls; zero floats, zero asserts, zero division operators).
- Updated Abstract and Section 1 to summarize all uniform spectral results, clarify the exact scope of the unchanged v1.0.1 Lean 4 integer declarations, and attribute the $5\times 4$ uniform simplicity and accumulation result to Pineda Montoya et al. Corollary 6.39.

## 1.0.2-rc1 — 2026-12-14
- Proved Theorem 3 (necessary and sufficient spectral-multiplicity criterion for corner-vanishing eigenmodes on uniform cubical grids), Theorem 4 (Palindromic Reflection Principle and infinite $(5 \mid m, 3 \mid k)$ golden-ratio resonance family at eigenvalues $(5 \pm \sqrt{5})/2$), and Proposition 5 (complete uniform-weight spectral simplicity classification across all seven Table 1 grids, showing only $5\times 4$ and $7\times 3$ are simple).
- Upgraded `verification/verify_cubical_persistence_v2.py` to zero division operators (`truedivs=0`, `floordivs=0`), zero floats, zero asserts, adding checks 15–17 (`golden_fam=OK`, `uniform_simplicity=OK`, `corner_rank_criterion`).
- Updated `paper/main.tex` metadata (`hidelinks`, `b2agi.com` and `transoperability.org`, Concept/Prior DOI separation, common keywords), `RUN_RECORD.md`, and neutralized internal check tags across all archive files.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-03
- First public release.
