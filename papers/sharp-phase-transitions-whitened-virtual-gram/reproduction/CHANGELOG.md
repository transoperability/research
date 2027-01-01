# Changelog

## 1.0.1 (January 2, 2027)
Post-release review delta from 1.0.0 (`https://doi.org/10.5281/zenodo.25406452`):
- **Abstract, Theorems 1–2 (interval sharpness narrowed to certified points):** Replaced unproved continuum sharpness claims (`[0, 1/1000]`, `[0, 1/100]`, `[0, 1/20]`, `[0, 1/5]` for `delta = 0`, and "exact 15 across the entire continuum") with point-certified 15-node SPD witnesses at `e in {1/1000, 1/100, 1/20, 2/25}` (both `delta`) and `e = 1/5` (`delta = 0`), plus Bernstein-certified failure of 15-node PSD across `[97/1000, 1/5]` (`delta = 1`) paired with 14-node SPD witnesses at `e in {97/1000, 1/10, 3/20, 1/5}`. Explicitly noted `e = 0` failure on tested clustered 15-node arrays and listed full continuum sharpness in Open Question 2.
- **Abstract, Section 1, Table 2 (Lean 4 scope):** Clarified that pure `Init` Lean 4 (44 public theorem declarations, zero `sorryAx`, zero Mathlib) certifies the integer-arithmetic core lemmas only; operator-theoretic links (Clark compression to inertia windows, virtual-Gram transfer to negative eigenvalues) are proved in prose or tested numerically and are not formalized in Lean.
- **Theorem 3 (symbol definitions & conditional phrasing):** Defined `T`, `j_-`, `nu_-(K)`, `B_D`, and `alpha_1(15; h=2)` before Theorem 3, and restated codimension halving and `T < 2 => nu_-(K) = 0` as verified on 70/70 tested configurations and conditional on the inertia-window hypotheses.
- **Theorem 3(2) (repeated-pole correction):** Fixed `D(z) = (z+6)^4` to `D(z) = (z+6)^2` so the denominator is `D(z)^2 = (z+6)^4` at `e = 3, delta = 0`.
- **Section 5 (negative-control CLI):** Updated `--negative` description to `--negative 1`, `--negative 2`, `--negative 3` (Module 1) and `--negative` (Modules 2–3), each exiting with code `1`.
- **Theorem 1 witness list:** Added `e = 1/20` (step `10^5`) and `e = 2/25` (step `10^7`) to match `SUITE_3` in the verifier.
- **References & hygiene:** Added Clark (1972) and Liaw–Treil (2016), added Phys. Rev. E details for Goerlich et al. (2026), trimmed Abstract under 200 words, removed page-1 own version DOI line, aligned author block, and noted baseline source for Table 1. All 3 Lean 4 files and 3 Python verifiers remain unaltered from 1.0.0 (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0 (December 18, 2026)
- Initial release (`10.5281/zenodo.25406452`).
