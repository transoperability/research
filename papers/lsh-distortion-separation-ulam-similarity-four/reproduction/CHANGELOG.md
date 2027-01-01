# Changelog

## 1.0.4 (January 1, 2027)
- Post-release review repair above public version `1.0.3` (DOI `10.5281/zenodo.25855513`; prior `1.0.2` DOI `10.5281/zenodo.25840562`, `1.0.1` DOI `10.5281/zenodo.25829706`; concept `10.5281/zenodo.25819502`):
  - **Theorem 1 (`thm:dichotomy`, critical fix):** Removed the false suffix-fixing reduction from $n=1,2$ to $n=3$ (counterexample: $\pi=12,\sigma=21$ embeds to $123,213$ with $S_3=2/3 \neq 1/2=S_2$) and replaced it with direct partition-kernel realizations $S_1=[1]$ and $S_2=\tfrac{1}{2}I+\tfrac{1}{2}J$, alongside the existing $5$-partition certificate for $S_3$.
  - **Theorem 2 (`thm:sep`):** Noted that pairwise coprime annihilating factors identify each block with its spectral subspace and that $\operatorname{tr}(M_4)=96$ forces equal multiplicity $3$ for each pair of quadratic conjugate roots $3\pm\sqrt{13}$ and $3\pm\sqrt{5}$.
  - **Theorem 3 (`thm:lowconst`):** Clarified that the alternating-binomial bound replaces $3^L$ at the single application of Lemma~12 inside the proof of Theorem~7 (with Lemmas~8--9 hypotheses unchanged).
  - **Theorem 4 (`thm:upconst`):** Specified the real-$d$ relaxation ($d>0$, $2m\le k$, $B^{2d}\le m\le k\le n$) and concluded explicitly with the better of the Theorem~16 and $p_d\ge 1/n$ bounds.
  - **Remark (Nuclear-norm ceiling):** Added a remark after the exploratory SDP reference noting that $(43+3\sqrt{13})/48 = \|S_4\|_*/24$, so improvements must go beyond the spectrum.
  - **Metadata:** Updated version to `1.0.4` in `paper/main.tex`, `CITATION.cff`, and `README.md` (no top-level `doi:` in this review candidate). Verifier scripts and Lean certificates are unchanged from `1.0.3`.

## 1.0.3-rc1 (January 1, 2027)
- Delta repair above public version `1.0.2` (DOI `10.5281/zenodo.25840562`; prior `1.0.1` DOI `10.5281/zenodo.25829706`; concept `10.5281/zenodo.25819502`):
  - **Theorem 1 (`thm:dichotomy`):** Transport each feasible vector family by an isometry into the fixed space $\mathbb{R}^{2n!}$ before invoking Bolzano--Weierstrass, and explicitly note the limit Gram matrix converges to $S_n$.
  - **Theorem 2 (`thm:sep`):** Replaced "hold identically" with the exact $X_q$ eigenvalue margin factorization on $\Pi_{13}$ ($q \pm 3\sqrt{13}/q$, exceeding $|3\pm\sqrt{13}|$ by $(q-\sqrt{13})(1\mp 3/q) > 0$ for $q > \sqrt{13}$).
  - **Theorem 3 (`thm:lowconst`):** Tightened $\log b = 2X/L + o(1)$ with the ceiling-negligibility note and added the AM--GM tightness paragraph proving $3(48\ln 2)^{1/3}$ is optimal within Theorem 7 parameter choices alone.
  - **Verifiers (`verify_yang_2612_40672_exact.py`, `verify_yang_2612_40672_c99.c`):** Corrected `e_num` from `109601 * 8 + 9` (`876817`) to `109600 * 8 + 9` (`876809`) to match $\sum_{k=0}^7 1/k! + 9/(8\cdot 8!) = 876809/322560$; updated `paper/main.tex` accordingly.
  - **Metadata & Open Questions:** Updated version to `1.0.3-rc1`, removed top-level `doi:` from `CITATION.cff`, updated README lineage to prior public DOI `10.5281/zenodo.25840562`, and noted the $\mathfrak{S}_5$ irrep block dimensions (`1,1,4,4,5,5,6`) in the decisive step.

## 1.0.2-rc1 (January 1, 2027)
- Required fixes:
  - Theorem 1 (`thm:dichotomy`): Fixed compactness step by citing Yang Section 3.1's `2n!` span dimension reduction before applying Bolzano--Weierstrass.
  - Theorem 3 (`thm:lowconst`): Added the termwise proof of `sum_{s<=r} C(L,s) C(L-s-1,r-s) <= 2^r C(L,r)` and added check `(0)` confirming `L > 2k` for all sufficiently large `n`.
  - Theorem 4 (`thm:upconst`): Verified the remaining two Theorem 16 hypotheses (`log B >= 2` and `32nd <= Bm`) explicitly and connected Lemma 13 (`p_d <= S`) to `Delta_* <= sup S/p_d`.
- Recommended improvements & hygiene:
  - Section 1: Added a one-line justification for `Delta_vec(n) <= Delta_psd(n) <= Delta_*(n)`.
  - Theorem 2 (`thm:sep`): Made the block-PSD Gram vector rescaling explicit (`||a_pi||^2 = ||b_sigma||^2 = (43+3q)/12`).
  - Abstract: Clarified that `128e` cannot be lowered by choosing parameters in Theorem 16 alone.
  - Verifiers (`verify_yang_2612_40672_exact.py` and `verify_yang_2612_40672_c99.c`): Strictly reject `--negative` values outside `1..4` with exit status `2`, and certify `ln 2 < 7/10` and `e < 876817/322560 < 348/128` via pure-integer Taylor bounds inside `CHECK_7_CONSTANT_COLLAPSE`.
  - Removed the page-1 own-DOI banner for the review candidate; updated cover date/version to `1.0.2-rc1`, `January 1, 2027`, and refreshed `CITATION.cff`, `README.md`, and `SHA256SUMS`.

## 1.0.1 (December 31, 2026)
- Post-release review updates:
  - Theorem 4 (`thm:upconst`): Replaced the fixed-`delta` proof with the complete proof establishing both `Delta_*(n) <= 128e n log log n / log n < 348 n log log n / log n` (via `m = floor(k/2)`, `B = floor(m^(1/(2d)))`) and optimality (no constant `C < 128e` follows from Theorem 16, Lemma 13, and `p_d >= 1/n` alone).
  - Abstract, Section 1.2, and Subsection 4.1: Replaced "sharp alternating-binomial bound `2^r C(L,r)`" with the alternating-binomial sum `sum_{s<=r} C(L,s) C(L-s-1,r-s)`, at most `2^r C(L,r)`; retitled Subsection 4.1 to "Improved Boolean Extrapolation"; changed "tight asymptotic constant optimizations" to "asymptotic constant optimizations" in Section 1.2.
  - Updated cover date/version to `1.0.1`, added `type: article` in `CITATION.cff`, and refreshed `SHA256SUMS`. Verifier code and all other theorems are unchanged.

## 1.0.0-rc2 (December 31, 2026)
- Pre-flight formatting and metadata patch (cover date format, 9-word title, 4-line author signature, keyword parity, Acknowledgments, Open Questions).

## 1.0.0 (December 31, 2026)
- Initial release.
