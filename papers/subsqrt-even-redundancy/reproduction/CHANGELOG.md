# Changelog

## 1.0.2 (2026-12-24)

- Corrected the weight-3 codeword count notation throughout the manuscript from `A_3(C)` to the dual count `A_3(C^\perp)` and added a self-contained derivation of the dual odd-incidence multiplicities `a_x` and all four moment identities.
- Narrowed the title, Abstract, and Theorem 1.1 to present `sqrt(5/6)` explicitly as the exact threshold of the linear-depth third-moment sieve (upper bound on `limsup n_0(2m) / 2^(m - 1/2)`), and removed unqualified priority wording from Theorem 1.3 and Table 3 (formerly Table 2).
- Added Section 2.1 and Table 1 summarizing all imported sieve symbols and identities, and added the verified Zenodo DOI `doi:10.5281/zenodo.25398136` to Reference [3].
- Strengthened the proof of Theorem 1.1 to hold uniformly for all unbounded `t = n + w` (`w >= 0`) via exact `w^k` leading `n`-coefficients, tightened the Proposition 2.1 Case 1 monotonicity hypothesis to `alpha > 2/sqrt(7)`, and clarified the Case 3 two-factor monotonicity.
- Corrected the odd-redundancy Case 2 parity-dichotomy formula in Theorem 1.4 to include the `eps * M * (M - 1)` parity term and explicit admissibility parameters at `t = n = M`.
- Added an Open Questions paragraph, explicit Branch 2b Cauchy-Schwarz bound, and Figure 1 boundary equations; cleaned up PDF keywords and standardized the AI disclosure statement. The pure-integer verifier `verify_subsqrt_even_redundancy.py` is unchanged (byte-identical to v1.0.1).

## 1.0.1 (2026-12-23)

- Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25314385`), corrected Table 2 row `r = 16` from `Prior D=10 = 183` and `Gain vs. D=10 = -8 cols` to `184` and `-9 cols`, matching `floor(2^7.5) + 3 = 184` and the proof text in Section 6.
- Tightened the informal column-savings gloss in Theorem 1.2 from "more than `(1/15) * 2^(m - 1/2)` columns" to "more than `(1/15) * 2^(m - 1/2) - 1` columns" (reducing the onset to a `14/15` fraction of `2^(m - 1/2)`, i.e., nearly `(1/15) * 2^(m - 1/2)` columns below the barrier) to account for ceiling rounding in `ceil((14/15) * 2^(m - 1/2))`.
- Added Table 2 prior-frontier pure-integer verification and `--negative` control mode (exit code `2`) to `verify_subsqrt_even_redundancy.py`.
- Standardized package metadata (`CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS.txt`), author/version header block, and keyword list.

## 1.0.0 (2026-12-16)

- Established the linear-depth sieve threshold `alpha* = sqrt(5/6)` (and `alpha*/sqrt(2) = sqrt(5/12)`) at optimal linear depth ratio `D/n = 1/7`, driven by the shared factor `(6*alpha^2 - 5)` across Case 1 and Case 3.
- Proved the uniform sub-`2^((r-1)/2)` even-redundancy infinite-family theorem `n_0(2m) <= ceil((14/15) * 2^(m - 1/2))` for all `m >= 10` via shifted-variable positive-coefficient certificates.
- Certified finite sub-`2^((r-1)/2)` exclusions: `n_0(16) <= 175` (`D = 21`), `n_0(18) <= 341` (`D = 44`), and `n_0(20) <= 671` (`D = 92`).
- Proved the structural parity dichotomy explaining why odd redundancy `r = 2m + 1` is blocked at `2^m` for every depth `D >= 1` while even redundancy breaks strictly below `2^((r-1)/2)`.
