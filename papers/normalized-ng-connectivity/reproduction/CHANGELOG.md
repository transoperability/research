# Changelog

## 1.0.0 (2026-12-25)
- Initial release addressing Conjecture 1 of Sun, Zhang, and Das (`arXiv:2612.39064v1`) = Conjecture 3.3 (p. 7) of Faught, Kempton, and Knudson (`arXiv:2304.01979`).
- Proves the bound and extremal characterization for every `n >= 32` (`n >= 238` via shifted-cube envelope of Lemma 1; `32 <= n <= 237` via exact integer `(x_max, alpha)` box-cover certificate across 8 grid blocks).
- Adds a new lemma under `lambda_2 <= 1/100` and exact Bernstein constant optimizations (`c = 15` for `n >= 2^96`; `c = 8` for `n >= 10^48`) addressing Remark 4.3 (p. 18).
- Includes exact rational `LDL^T` verification for `n = 4, 5, 6` and honest scope disclosure for Lean arithmetic checks and open range `7 <= n <= 31`.
