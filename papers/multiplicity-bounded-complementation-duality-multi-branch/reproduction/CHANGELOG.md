# Changelog

## 1.0.6 (2027-01-01)
- **Abstract scope fix**: Clarified that blocked $c$-greedy ceilings along primorials are rescued by the largest coprime prime power below the ceiling, attaining exact equality to the $c$-triangular bound in all rows through $m_5$ (removing the over-broad phrasing before the $m_6$ and $m_7$ exceptions).
- **Open Questions clarification**: Qualified $(m_6, c) = (30030, 3)$ ($\Delta_3 = 56$) as the first triangular-equality failure among the rows of Table 1, and added the earlier sub-maximal failure $(m, c, q) = (30, 2, 113)$ ($\Delta_2 = 32$, triangular bound $10$, ten smallest $2$-bounded summands $1,1,2,2,3,3,5,5,6,6$ summing to $34 > 32$, so $L_2^*(30; 32) = 9 < 10$).
- **Extended $m_7 = 510510$ verification**: Added verified results for $c = 5, 6, 7, 8$ ($q = 8709121, 10450943, 12192769, 13934579$; $\Delta_c = 0, 2, 0, 14$; $f_c^*(qm_7) = 647, 773, 903, 1020$, attaining equality in both bounds in all four cases), showing the sharp break at $c = 4$ is isolated through $c = 8$.
- **Verifier hardening**: Extended `evidence/verify_m7.py` to check `m_7` ($c = 2..8$) and `(30, 2, 113)`, added a `--negative` fail-fast check (mutating expected `508 -> 509`, exit `1`), and documented the `numpy` dependency (`tested with numpy 2.1.3`) in `README.md`.
- **Metadata & run record**: Updated version to `1.0.6`, cover date to `January 1, 2027`, moved `v1.0.5` (`doi:10.5281/zenodo.25772743`) to previous public versions, removed the unminted self-DOI, and updated `RUN_RECORD.md` to describe the exact packaged files listed in `SHA256SUMS` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.5 (2026-12-30)
- **Must-fix 1**: Synced `RUN_RECORD.md` directly to exact packaged bytes and SHA-256 hashes of `paper/main.tex`, `paper/main.pdf`, `evidence/verify.py`, and `evidence/verify_m7.py` (no candidate-vs-deposited mismatch).
- **Recommended 1**: Added classical background sentence in the Introduction and four bibliography entries (Srinivasan 1948, Stewart 1954, Sierpiński 1955, Schwab–Thompson 2017 `arXiv:1701.08504`).
- **Recommended 2**: Updated `evidence/verify.py` to assert exact expected endpoint `(lb, f_c^*(qm))` tuples `(3, 3)`, `(4, 8)`, `(14, 15)` and to print `m30030_c3_L56=15` in the pass token.
- **Recommended 3**: Defined primorial notation `m_k` (product of the first `k` primes) on first appearance in the Abstract.
- **Optional 1 & 2**: Removed duplicate `# Changelog` heading; added a `Sharp LB` column alongside `Tri. LB` in Table 1.
- **Primorial `m_7 = 510510` extension**: Added the three `m_7` rows (`c = 2, 3, 4`; `q = 3483643, 5225471, 6967273`; `f_c^*(qm_7) = 259, 389, 508`) to Proposition 2, Table 1 (now 19 rows), Abstract, and Open Questions, establishing `(m_7, c) = (510510, 4)` (`Delta_4 = 24`, `L_4^*(m_7; 24) = 12`) as the first primorial row breaking sharp `L_c^*`-deficit equality (`507 < 508`), with witness `x = 488374 * q + (q - 2)` verified by `evidence/verify_m7.py`.
- **House hygiene**: Updated cover date to `December 30, 2026`, removed trailing slash on `https://www.transoperability.com`, omitted unminted own-version DOI, removed non-clickable link macro, and moved v1.0.4 (`doi:10.5281/zenodo.25729490`) to Previous public versions.

## 1.0.4 (2026-12-29)
- **Must-fix 1 + Gift 1**: Added admissible scope qualifier (`c = 3 (mod 4)`) to the `m = 2` endpoint strictness criterion (`admissible c >= 19`) and proved it in one line via `3c^2 - 54c - 25 >= 0` (equals `32 > 0` at `c = 19`).
- **Recommended 1 (Gift 2)**: Extended Corollary 1 to the full range `c*sigma*(m)/2 < q <= c*sigma*(m) + 1` including the endpoint.
- **Recommended 2 (Gift 3)**: Extended Table 1 and Proposition 2 to `m_6 = 30030` (`c = 2, 3, 4`, `q = 193513, 290249, 387071`, `f_c^*(qm_6) = 126, 183, 260`), distinguishing triangular equality (15/16 rows; breaks at `c = 3, Delta_3 = 56`) from sharp `L_c^*`-deficit equality (16/16 rows).
- **Recommended 3**: Added copy-sorting justification for `S_min(r, c)`.
- **Recommended 4**: Accelerated `verify_formula_only` in `evidence/verify.py` using exact pair-profile aggregation (16 rows including `m_6 = 30030` verified in ~15 s per mode) and added `sys.exit(0 if overall else 1)`.
- **Optional 1 & 2**: Replaced "exact c-triangular deficit lower bound" with "explicit c-triangular deficit lower bound" in Abstract and clarified disjointness / range inclusion in Theorem 2 proof.


## Version 1.0.3 (December 27, 2026)

- Corrected the Open Questions item on strictness at the endpoint $q = (c\sigma^*(m)+1)/2$ ($m = 2^e$, $c$ odd) following post-release review: $(m,c,q)=(2,19,29)$ is the first strict endpoint case for $m=2$, whereas strictness already occurs at $(m,c,q)=(4,5,13)$ (and $(4,9,23)$). Added the exact $m=2$ criterion ($c \ge 19$ vs. equality at $c=3,7,11,15$) and $L_c^*(2;q)=(5c+1)/4$ for $c \equiv 3 \pmod 4$.
- Updated cover page and metadata for v1.0.3: moved v1.0.2 (`doi:10.5281/zenodo.25673375`) to previous public versions, omitted any unminted own-version DOI, placed topic keywords ahead of house keywords in the visible Keywords line and `CITATION.cff`, added `license: CC-BY-4.0`, removed the trailing slash from the author website URL, and added safe `xurl`/`url` loading.

## Version 1.0.2 (December 27, 2026)

- Added a self-contained proof of the characterization of $c$-unitary practical numbers (Proposition 1), including the empty-product boundary $0 \le j \le k-1$ and explicit domain $[0, c\sigma^*(n)]$ for $\ell_c^*(n; x)$ with $\ell_c^*(n; 0) = 0$.
- Corrected the bibliography entry for Campbell to `arXiv:2612.01830 (2026)` and detached it from the $c$-unitary practical definition and characterization.
- Added the proof of the endpoint case $q = (c\sigma^*(m)+1)/2$ inside Theorem 1(3), so the $c$-triangular deficit bound holds unconditionally across the full range $\frac{c}{2}\sigma^*(m) < q \le c\sigma^*(m)+1$.
- Stated the sharp $L_c^*$-deficit bound as Corollary 1 and tightened the minimum-sum inequality wording in the proof of Theorem 1(3).
- Extended Table 1 from 9 to 13 rows by adding $(m,c,q) = (210,4,2297)$ and $m_5 = 2310$ ($c = 2, 3, 4$: $q = 13807, 20731, 27647$).
- Upgraded `evidence/verify.py` to check `is_prime_power(q)`, `gcd(q, m) == 1`, and maximality of $q$ for all 12 maximal rows of Table 1, verify three endpoint instances `(2,3,5)`, `(4,5,13)`, `(2,19,29)`, and reject unexpected CLI arguments with exit code `2`.
- Formatted manuscript to A4 (`T1`/`lmodern`), `December 27, 2026` cover date, concise 9-word title, and updated four-line signature with Concept DOI and previous-version DOIs only.
