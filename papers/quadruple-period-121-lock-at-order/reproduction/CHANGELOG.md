# Changelog

## Version 1.0.2 (2026-12-24)

Revisions addressing post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25585659`):

- **Theorem 1 & Proof**: Tightened the exact wording of the evaluated-grid guarantee across `6 <= m <= 1004` to state precisely that at `k = 2m - 10 + o(m)` there is a non-empty integer interval `[c_min(m), c_max(m)]` with `A(m, k, c) <= 0` on it and `A(m, k, c) > 0` at `c_min(m) - 1` and `c_max(m) + 1` (removing the stronger global uniqueness phrasing "form one non-empty interval").
- **Corollary 1**: Clarified `(and, besides m=1004, at no other jump order in 132 <= m <= 1004)` and `versus a first period 145 = 25 + 5*24 (decided at m_49 = 1100)`.
- **Metadata**: Bumped version metadata to `1.0.2`, pointing previous version to `doi:10.5281/zenodo.25585659` (`v1.0.0`: `doi:10.5281/zenodo.25546856`, Concept DOI: `doi:10.5281/zenodo.25546855`). `verify_h147.py` and `fig1_h147.png` are unchanged from Version 1.0.1.

## Version 1.0.1 (2026-12-24)

Revisions addressing post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25546856`):

- **Corollary 1**: Corrected the claim that the tail slope `198/97` measured from `m = 131` was "first achieved at `m = 810`"; it is also attained at `m = 616, 713, 810, 907`, and `1004` (and at no other jump order in `132 <= m <= 1004`).
- **Theorem 1 & `verify_h147.py`**: Upgraded the verifier to evaluate all `999` integer orders `6 <= m <= 1004`, every interior integer of all `45` jump transition windows (`2,540` evaluations), `(6, 3)` on `6 <= c <= 3000` (`2,995` evaluations), and next-gap clearance `A(m, k+1, c) > 0` on `[max(k+4, cmin-10), cmax+13]` (`55,690` evaluations), using rigorous pure-integer dyadic interval arithmetic with exact binary-splitting fallback. Added `--negative` mutation control and `25`-point cross-check against binary splitting. Stated maximality explicitly within the scanned `(k, c)` ranges.
- **Section 1 & metadata**: Defined `g_c(a) = W(c+1, a)/W(c, a)` and `f_{d,c}(a) = W(d, a)/W(c, a)` explicitly, updated the Concept DOI in `README.md` to `10.5281/zenodo.25546855`, aligned the page-1 header block and PDF keywords, and clarified that the static AST audit is run externally.
