# Changelog

## Version 1.0.4 (December 25, 2026)

- Post-release review revision of v1.0.3 (`10.5281/zenodo.25627049`):
  - **Required 1 (PDF metrics):** Synchronized `README.md`, `RUN_RECORD.md`, and `CHANGELOG.md` to actual compiled `paper/main.pdf` metrics (11 pages Letter, 315,452 bytes).
  - **Required 2 (negative-control notation):** Unified `README.md` and `RUN_RECORD.md` tamper-test notation to `--negative {1,2,3}` (invoking each integer value separately; each exits with code 1).
  - **Required 3 (author header):** Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` in the `paper/main.tex` author block.
  - **Recommended 1 (bibliography):** Completed Sezener–Öztop (2015) citation with *Neural Computation* 27(8) (2015), 1796--1823 and `https://doi.org/10.1162/neco_a_00750`.
  - **Recommended 2 (independent checker):** Added `--sections` selector and `flush=True` to `verification/check_independent_sign_density.py` (sections `A,B,C,D,E,G` pass cleanly).
  - **Recommended 3 (`CITATION.cff`):** Removed `repository-code` pointing to `.org` (not a code repository); updated version to `1.0.4` and previous version DOI to `10.5281/zenodo.25627049`.
  - **Optional 1–3:** Cleaned `pdfkeywords` to topical terms only; renamed `A(z)` to `A_0(z)` in Lemma `lem:split`; added the exact-boundary remark after Corollary `cor:n16` (`n = 15` admits no `8k + s` decomposition with `k >= 2`, `0 <= s <= 7`).

## Version 1.0.3 (December 25, 2026)

- Post-release review revision of v1.0.2 (`10.5281/zenodo.25617815`):
  - **Required 1 (metadata):** Synchronized `README.md`, `CITATION.cff`, `RUN_RECORD.md`, and `CHANGELOG.md` to Version 1.0.3, previous version DOI `10.5281/zenodo.25617815` (v1.0.2), `--negative 1, 2, 3`, and actual PDF metrics (11 pages Letter, 315,401 bytes).
  - **Required 2 (bibliography):** Corrected Sezener–Öztop reference to C. E. Sezener and E. Öztop, *Minimal sign representation of Boolean functions: algorithms and exact results for low dimensions*.
  - **Recommended 1–4:** Specified `M_3^r(f)` convention scope (`r >= 0` strict, `r >= 1` non-strict) in Open Questions; added the `2^{m(k-1)}` scaling factor explanation in the Proposition proof; aligned Contribution 2 to `s >= 0`; reordered `CHANGELOG.md` newest-first.
  - Header updated to include both `https://www.transoperability.com/` and `https://www.transoperability.org/`.

## 1.0.2 — December 25, 2026
- Post-release review updates (v1.0.0 verifiers and Lean 4 file preserved verbatim with superseded-number warning):
  - **CRITICAL (iterated non-strict boundary):** Restricted non-strict iterated gap claims for $M_3^r(f)$ and $L_2^r(f)$ to $r \ge 1$ ($r = 0$ is strict only; $d_{\mathrm{in}}^{\mathrm{ns}}(f)$ remains unresolved). Updated Abstract, Introduction item 4, Theorems `thm:m3r` and `thm:l2r`, Table caption, Open Questions, and `verify_repaired_bounds_v101.py` (`REPAIRED_R0_LABEL=strict_only`).
  - **CRITICAL (Lemma `lem:split` hypothesis):** Added explicit hypothesis $\emptyset \in W_{h_j}$ for every block $j$ (equivalently each $h_j$ is non-balanced) and fixed the proof's constant-term subtraction step; added explicit one-line verification at each application site ($M_{k,s}$, $M_3^r$, $L_2^r$).
  - **L₂ block-splitting proof:** Inserted the complete explicit decomposition $Q(z,x,y)=c+A(z,x)+B(z,y)$, margin inequalities, and disjoint-half proof into Theorem `thm:l2r`.
  - **Öztop §6 attribution scope:** Narrowed claims in Abstract, Introduction item 3, and Corollary `cor:n16` proof to state existence of a monotone function with a non-strict gap for every $n \ge 16$ (does not prove non-strict gap for Öztop's own $G_m$ or for $7 \le n \le 15$).
  - **Zenodo metadata title note:** Title for v1.0.2 MUST be `... (n >= 16)` (previous Zenodo live metadata displayed `n <= 16`).
  - **Recommended updates:** Widened $M_{k,s}$ definition to $s \ge 0$; clarified $B$ avoids cancelling constant, $z_1$, or $z_2$ coefficients in $M_3^{r+1}$; trimmed Theorem `thm:mks` title; split Abstract gap notation ($d_{\mathrm{in}}^{\mathrm{strict}}-d^{\mathrm{strict}}$ and $d_{\mathrm{in}}^{\mathrm{ns}}-d^{\mathrm{ns}}$); added Sezener–Öztop (2015) bibliography entry; added `--negative 3` ($L_2$) control to `verify_repaired_bounds_v101.py`; labeled legacy v1.0.0 suites 5--6 and Lean `thm09`--`thm11` coefficients as superseded ("do not cite").
  - Synchronized Version 1.0.2, Date December 25, 2026, PDF (11 pp. Letter, 314,536 B), and Concept DOI 10.5281/zenodo.25575526 (prev. v1.0.1: 10.5281/zenodo.25609309).

## Version 1.0.1 (December 24, 2026)

- Post-release review revision addressing six required fixes:
  1. Replaced Lemma `lem:split` (Block splitting) and its proof with the exact Fourier decomposition `Q(z,x) = C(z) + sum_j A_j(z, x^{(j)})`, explicit threshold-constant selection to turn strict order separation into strict sign representations, and complementary `T`-subset disjointness.
  2. Dropped the unproved pure-`z` lower bound of `k` / `k-1` terms and lowered it to `1` term (`C(-1,...,-1) < 0`). Updated `M_{k,s}` lower bounds to `18k - 8 + s` (both conventions), gap `>= k - 1`, ratio of bounds `18/17`, and `M_3^r` lower bound to `v(r) >= 9*5^r + 1` (gap `>= (5^r+3)/4`, `r=5` gap `782`). Corollary `n >= 16` (`28+s > 27+s`) remains valid unchanged.
  3. Removed the incorrect `L_2^r` non-strict superlinear gap claim; stated the unconditional gap `>= 1` at every level and the conditional strict superlinear gap `(3^r+1)/2 = Omega(n^{log_2 3})` (assuming the constant term is nonzero in every Fourier-supported representation at every level).
  4. Added the explicit definition of the padded block function `h_s` and the asymmetric iterated upper-bound constructions `Q` for `M_3^r` and `L_2^r`.
  5. Narrowed Section 6 (Verification) and `README.md` descriptions to reflect exact verifier scope (finite base instance, upper-bound margins, `M_2`/`L_2` Fourier structure, and closed-form arithmetic assuming the lower-bound recurrences). Added `verification/verify_repaired_bounds_v101.py`.
  6. Added concept DOI `10.5281/zenodo.25575526` alongside previous version DOI `10.5281/zenodo.25575527`. Added O'Donnell–Servedio (2008) citation to distinguish weak PTF density from Saks's non-strict convention.

## Version 1.0.0 (24 December 2026)

- Initial release presenting the oscillation-dominance block-splitting lemma, linear monotone gap family `M_{k,s}` (`n = 8k + s`), computer-free proof for `n >= 16` under Saks's non-strict convention using Öztop's analytic strict values (`arXiv:2612.33232v1`), iterated monotone `M_3^r(f)` gaps (`Omega(n^{log_3 5})`), and iterated selector `L_2^r(f)` gaps (superseded in v1.0.1; see above).
- Preserved v1.0.0 Python and C99 integer verifiers (`TOTAL_FNV1A_64=5a6ae261c10ba173`) and negative controls (`--negative 1,2,3` exit 1).
