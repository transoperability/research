# Changelog

## 1.0.2 (2026-12-22)
- Restated Theorems 3.1 and 3.2, Abstract, Section 1, Table 1, Figure 1, and Open Questions strictly as certified exclusions of the depth-<=9 relation-code sieve functionals (`n_0^{sieve}(13) <= 65`, `n_0^{sieve}(14) <= 93`), adding an explicit counterexample (`r = 13, n = 70, A_3 = 651`) showing why unrestricted `[n, n-r, >=3]` codes do not satisfy `A_3(C) < n`, and clarifying that "sharp" refers to the Case-2 sieve wall `c_2 = 0` at `n = 64`.
- Qualified the Abstract statement of Theorem 2.1(1) so identical vanishing `c_2 = 0` for `D >= 5` is stated for `m >= 4` (with `c_2 <= 0` for `m >= 3, D >= 1`).
- Completed the algebraic proof of Theorem 2.1(1) with an exact Cauchy-Schwarz identity proving `T - S_2^{target} >= 0` for all witnesses with `z_tot >= 2^m - 1`, paired with the explicit seven-case exclusion (`p + iota <= 3`) of `z_tot <= 2^{m-1} - 1` for `m >= 4, D >= 5`.
- Tightened Theorem 2.1(3) eq. (4) to `n = t = 2^{m-1} + 5 < 2^m - 1` (`m >= 4`), documented exact verified ranges in Section 4, aligned the docstring version header of `verification/verify_wall_r13_r14.py` to Version 1.0.2 (executable logic unchanged), and updated house metadata, date, and separate Acknowledgments / AI Disclosure sections.

## 1.0.1 (2026-12-17)
- Public release (`doi:10.5281/zenodo.25398094`).
- Corrected diagnostic failure messages in `verification/verify_wall_r13_r14.py` (lines 506 and 549), restored math-mode notation in Acknowledgments, fixed ASCII PDF `/Title` metadata, added previous-version DOI, promoted `Open questions`, and added `RUN_RECORD.md`.

## 1.0.0 (2026-12-16)
- Initial public release (`doi:10.5281/zenodo.25310963`).
