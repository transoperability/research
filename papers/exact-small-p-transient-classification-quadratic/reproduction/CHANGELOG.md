# Changelog

## 1.0.3 — December 24, 2026 (post-release review)
- **Title & Abstract scope:** Updated title and `pdftitle` to *"Conjectured Exact Small-$p$ Transient Classification ... (certified for $d \le 25$)"*, and replaced the Abstract lead sentence with *"determine ... exhaustively for $d \in \{2,\dots,25\}$ (324 instances) and conjecture exact closed forms for every $d \ge 2$ (no analytic proof for $d > 25$ is given)."*
- **Conditionality of $\mu$ bounds (Abstract, At a Glance, Corollary 4, Table 2 Gate 8):** Explicitly stated that the uniform bounds $\mu \le 9$ (all $d \le 25$) and $\mu \le 6$ (odd $d \le 25$) are conditional on the $q \ge 1$ asymptotic formulas of `Jung2026b` (whose proof status is stated there).
- **Precision cleanups:** Added the `(S : K_S) = {y in Z : y + K_S subseteq S}` equivalence note (`0 in K_S`) in Section 1; corrected Conjecture 3(3) lead wording (alternation holds up to `d/2`, while above `d/2` only even `r` shift by `+1`); marked Remark 5 conditional on Conjecture 3; tightened Open Question 2 wording. Verifier code unchanged.

## 1.0.2 — December 23, 2026 (post-release review)
- **Conjecture 3(3) domain fix (p. 3):** Changed `3 <= r <= d/2` and `4 <= r <= d/2` to `3 <= r <= min(d/2, d - 6)` and `4 <= r <= min(d/2, d - 6)`. At `(d, r) = (10, 5)`, `r = d - 5` lies outside the interior shift interval and has true value `mu = 9 = mu_asym`, not `8`. All computed values, Table 1, Corollary 4 bounds, Remark 5 (`d >= 14`), and every even `d >= 12` are unchanged.
- **Right-tail parity clarification (Abstract, At a Glance, Section 2 after Conjecture 1, Section 3):** Corrected statements that previously said the right tail depends only on `s = d - r` / forgets `d` completely. For even `s`, the deficit depends on the parity of `d` (`(s(s-4)-6)/2` for even `d` vs. `(s(s-4)-2)/2` for odd `d`); the two parity branches coincide verbatim as `(s(s-4)-5)/2` for odd `s >= 7`.
- **Minor text and compatibility cleanups:**
  - Section 1: Added `(S : K_S) = {s in S : s + K_S subseteq S}`, explicitly noted `r = d` for `d = 4` in `mu_asym`, and cited `Jung2026a`.
  - Conjecture 3(1): Clarified "(and for all `r` when `d <= 8`)".
  - Section 3: Noted the right-tail sawtooth depends on the parity of `s`.
  - Verifier: Replaced `int.bit_count()` with `bin(...).count("1")` for Python 3.9+ compatibility (all numerical outputs unchanged).
  - Packaging: Updated `README.md` (`SHA256SUMS`, 5-page count, Python >= 3.9) and labeled prior DOI `10.5281/zenodo.25512497` (v1.0.1) and Concept DOI `10.5281/zenodo.25467807`.

## 1.0.1 — December 22, 2026 (post-release review)
- Relabeled unproved all-`d` statements (former Theorems 1 and 3) as Conjectures 1 and 3, verified exhaustively for `2 <= d <= 25` (`q = 0`, 324 instances).
- Scoped Corollary 2 as conditional on Conjecture 1 and retitled Corollary 4 for `d <= 25`.
