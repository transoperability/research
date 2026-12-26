# Changelog

## Version 1.0.3 (2026-12-24)

Correction and hygiene revision following post-release review.

- Fixed notation in the final sentence of the Proof of Theorem 2: replaced `\mu(S) = 1` with `\mu(\mathrm{tr}(K(S))) = 1` so it matches the definition of `\mu(j)` as the minimal generator count of the canonical trace ideal.
- Closed the remaining gap case in the Proof of Theorem 2: for every gap `r < R`, `r <= (m-1)b` implies `ceil(r/b) <= m-1`, so `w_r = (q + 1 + ceil(r/b))e + r <= (q+m)e + r < (q+m)e + R`.
- Added the explicit definition `q_F(j) = floor(F_j / e_j)` in Section 1 (Setup and Notation) before its use in Corollary 1.
- Removed the stale duplicate DOI line (`10.5281/zenodo.25515906`) from `README.md`, retaining only `https://doi.org/10.5281/zenodo.25553715`.
- Updated manuscript date and package metadata to Version `1.0.3` (December 24, 2026). The verification script `verification/verify_self_w2_p01_oq81.py` is unchanged.

## Version 1.0.2 (2026-12-23)

Correction and hygiene revision following post-release review.

- Corrected the "Why it is beautiful" note in At a Glance (p. 1): at `w=3`, `t(-2)-t(j_L)=2` would yield `0`; instead the type drops by `1` from `t(-2)=2` to `t(j_L)=1`.
- Fixed the Apéry-set normal-form step in the Proof of Theorem 2 to include multiples of the generator `e`: elements of `S_j = <e, e+a, ..., e+b>` are `u + ne` with `u in s[a,b] subseteq U` and `n >= s`, forcing `s >= ceil(u/b)` and hence `u + ne >= u + ceil(u/b)e`. Also corrected `[kb, kb]` to `[ka, kb]`.
- Corrected Open Question 2 to the echo lattice `j_L(k) = -2 - 2km`, `j_R(k) = 2m + 2km` (`k >= 2`), recording the observed `k = 2` invariants and `w = 5` symmetry.
- Scoped Open Question 3 to tested `w in {5,7,9}` and `m in {2,3,4,5}` (and open proof for odd `w >= 5`), noting that at `w = 3` the lag is `0`.
- Added citation to Herzog, Hibi, and Stamate (*Israel J. Math.* 233 (2019), 133–165); referenced `Figure 1` in Section 3; escaped braces in `pdftitle`; removed bare `ToT` from `pdfkeywords`; fixed `SHA256SUMS` filename and removed duplicate legacy DOI line in `README.md`.

## Version 1.0.1 (2026-12-22)

- Added complete direct Apéry-set proof of Theorem 2 (`w=3` Gorenstein emergence for all `m >= 2`).
- Scoped Theorem 1 and Corollary 1 to the certified tested range `w in {5,7,9}`, `m in {2,3,4,5}`.

## Version 1.0.0 (2026-12-20)

- Initial release.
