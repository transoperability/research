# Changelog

## Version 1.0.5 (December 25, 2026)
Post-release review revision (superseding v1.0.4, `doi:10.5281/zenodo.25616941`):
- **PDF metadata & DOI lines:** Removed non-topical tags (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `pdfkeywords` in `paper/main.tex` and removed all `unassigned-DOI placeholder` labels across `paper/main.tex`, `README.md`, `CHANGELOG.md`, and `RUN_RECORD.txt`.
- **Figure 1 reproducibility:** Added `verification/generate_fig_oq98.py`, regenerated `paper/fig_oq98.png` with explicit `Δ_I(S_{m_k - j})` y-axis label and `(j ≤ 2 gated)` legend qualifiers.
- **Boundary sharpness & polish:** Added the uncertified `p_L = 5` and `j = 4` k-independent overshoot observation to Remark 1, added `.org` to the page-1 author block, and named Herzog, Hibi, and Stamate explicitly in Acknowledgments.
- **Verification:** `verification/verify_self_w2_p01_oq98.py` unchanged from 1.0.4 (`178/178 PASS` in standard and `-O` modes; `--negative` `0/178` exit 1; `--bogus` exit 2).

## Version 1.0.4 (December 25, 2026)
Post-release review revision:
- **Figure 1 regenerated from exact integer data:** Panel (a) title updated to `(a) Certified Slope Law \sigma(k, p_L) = 2(k-2)p_L + 2 (k \le 6)` (removed "Universal"); Panel (b) y-axis relabeled to `\Delta_I(S_{m_k - j})` and uncertified `j = 3` points (`w_L = 3, 4` at `p_L = 7`) drawn with open markers. Figure 1 caption (b) updated to match.
- **Canonical ideal and floor definitions:** Explicitly defined $K(S)$ and noted the shift relative to the standard Herzog--Hibi--Stamate normalization; added a brief justification of the floor expression for $\Delta_I(S)$.
- **Bibliography and metadata:** Updated `HHS2016` to *Israel J. Math.* **233** (2019), 133--165 (`doi:10.1007/s11856-019-1898-y`, `arXiv:1612.02723`) and `HHS2020` to *Semigroup Forum* **103** (2021), 550--566 (`doi:10.1007/s00233-021-10205-x`, `arXiv:2008.01428`). Cleaned `pdfkeywords` to topical terms only. Updated version/date to `1.0.4` / `December 25, 2026` (prior v1.0.3 DOI: `10.5281/zenodo.25604811`; published v1.0.4 DOI: `10.5281/zenodo.25616941`).
- **Verifier CLI validation:** Bumped verifier version string to `1.0.4` and added strict CLI argument validation so unknown arguments print `usage: verify_self_w2_p01_oq98.py [--negative]` to `stderr` and exit with code `2`.

## Version 1.0.3 (December 24, 2026)
Post-release review revision:
- **Title and section heading:** Scoped "The Universal Bilinear Countdown Slope Law" to "The Certified Bilinear Countdown Slope Law $\sigma(k,p_L) = 2(k-2)p_L + 2$ ($k \le 6$)" across the title, `pdftitle`, Section 2 heading, Figure 1 caption, Introduction, and `README.md`.
- **Remark 1 (`j = 3` scope):** Explicitly marked the `j = 3` linearity-breakdown values at $p_L = 6$ ($w_L = 3, 4$) and linearity at $p_L = 7, 8$ as uncertified observations outside the 178-check verifier gate (`G3` and `G4` cover $j \in \{0, 1, 2\}$).
- **Table 2 caption:** Clarified that $w_L = 3, 4$ are gated for $p_L = 6, 7, 8$ only ($p_L = 9$ entries for $w_L = 3, 4$ are outside the 178 checks).
- **References and archive hygiene:** Added concept DOI `10.5281/zenodo.25469576` to `[3]` (`SelfOQ97`), prefixed the verifier docstring with `r` to eliminate `SyntaxWarning`, removed the unprinted `(AST_BAD_COUNT=0)` phrase in Section 3, deduplicated DOI lines in `README.md`, and updated version/date to `1.0.3` / `December 24, 2026`.

## Version 1.0.2 (December 22, 2026)
Post-release review revision:
- **Abstract (4th sentence):** Scoped the claim to exact computational certification of $\sigma(k, p_L) = 2(k - 2)p_L + 2$ for $2 \le k \le 6$, $p_L \in \{6, 7, 8, 9\}$ ($w_L \in \{1, 2\}$), and $w_L \in \{3, 4\}$ (one value of $k$ each, $p_L \in \{6, 7, 8\}$), stating explicitly that a proof for general $k$ is open.
- **Abstract (1st sentence) & Introduction:** Scoped periodicity wording to periodically spaced certified values.
- **Figure 1 caption (a):** Clarified that the two red rings at $p_L = 8$ mark points where $w_L = 3$ ($k = 4$, slope $34$) and $w_L = 4$ ($k = 3$, slope $18$) each agree with $\sigma(k, p_L)$.
- **Archive metadata:** Removed the duplicate old DOI line in `README.md`, fixed `SHA256SUMS` filename reference, removed the unprinted `DUAL_MODE_DIFF` token description, and clarified `RUN_RECORD.txt`.
- **Verification:** Unchanged script; 178/178 gates pass identically in normal and `-O` modes (`--negative`: 0/178, exit 1).

## Version 1.0.1 (December 22, 2026)
Post-release review revision:
- Distinguished $I(S) = (S : K(S))$ from $D(S) = (S : \mathbb{N})$, renamed $\Delta(S)$ to $\Delta_I(S)$, and replaced nearly Gorenstein zero claims with inverse-canonical-gap zeros.
- Restored multiplicity generator $e = x - d$ in the manuscript, `README.md`, and verifier docstring.
- Added Herzog–Hibi–Stamate citations and Open Question 1.

### Packaging update (2026-12-25)

- Replaced `import os` with `from pathlib import Path` in `verification/generate_fig_oq98.py` (`Path(__file__).resolve().parent.parent / "paper" / "fig_oq98.png"` and `.stat().st_size`). Manuscript, PDF, and `verification/verify_self_w2_p01_oq98.py` are unchanged.
