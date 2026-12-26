# Changelog

## 1.0.3 — December 24, 2026 (post-release review)
- **References (`[3]`, `SelfOQ96`):** Replaced the circular DOI `10.5281/zenodo.25469577` (which belongs to v1.0.0 of this record) with the Concept DOI of the mirror-shell prior paper, `10.5281/zenodo.25469536`.
- **Verifier gate names (`G1`, `G2`):** Renamed `G1_wL1_nearly_gor_zeros` to `G1_wL1_inverse_canonical_gap_zeros` and `G2_wL2_nearly_gor_zeros` to `G2_wL2_inverse_canonical_gap_zeros` in `verification/verify_self_w2_p01_oq97.py` and Table 1 of `paper/main.tex` so the labels accurately reflect that `Delta_I = 0` certifies `tr(K(S)) = I(S)` rather than the nearly Gorenstein condition.
- **Scope labeling (Remark 1, Figure 1):** Explicitly marked the two concrete examples in Remark 1 and the panel (a) trajectory (`m = 6..21`) in Figure 1 as uncertified illustrations outside the 104-check verifier gate, and noted the legacy `Delta(S)` label in the rendered figure caption.
- **Header and metadata:** Updated version to `1.0.3` and date to `December 24, 2026`; listed published v1.0.2 (`10.5281/zenodo.25553833`) among prior published records alongside v1.0.1 and Concept DOI.

## 1.0.2 — December 23, 2026 (post-release review)
- **Introduction (p. 1):** Corrected the false inclusion `0 in K(S) <= S` to `0 in K(S) and S <= K(S) <= N`. Verified counterexample `S = <27, 31, 32>` (`p_L = 6, m = 3`): `F = 227`, `PF = {161, 227}`, so `66 = 227 - 161` lies in `K(S)` but not in `S`.
- **Abstract and README summary:** Replaced "Each zero is preceded by a linear sawtooth countdown" with "The zeros with `k = 2` and `k = 3` are each preceded by a linear sawtooth countdown" (`k = 1` is preceded by zeros).
- **Remark 2:** Corrected attribution of the `(w_L=1, m=14)` vs. `(w_L=3, m=12)` coincidence at `p_L = 6` so that only the `w_L = 1` side is stated as the `p_L = 6` instance of Theorem 1(4).
- **Minor text and packaging cleanups:** Added explicit `K_gen = {F(S) - f : f in PF(S)}` definition in Section 2, cited `Table 1` and `Table 2` in Section 4, added DOI `10.5281/zenodo.25469577` to reference `[3]`, trimmed trailing standalone abbreviation from `pdfkeywords`, prefixed verifier docstring with `r` to avoid Python 3.14 escape `SyntaxWarning`, aligned `README.md` (`SHA256SUMS`, removed duplicate DOI line, labeled Concept/1.0.1/1.0.0 DOIs), and kept historical verifier gate names unchanged for stdout digest compatibility.

## 1.0.1 — December 22, 2026 (post-release review)
- Distinguished `I(S) = (S : K(S))` from `D(S) = (S : N)` and renamed `Delta(S)` to `Delta_I(S)` throughout.
- Restored generator `e = x - d`, clarified Apéry-slice condition, added Remark 1 and Herzog–Hibi–Stamate citations.
