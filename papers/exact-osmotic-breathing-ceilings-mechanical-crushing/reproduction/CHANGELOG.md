# Changelog

## 1.0.2 (2026-12-26)
- **PDF metadata and Page 1 header (Must-Fix 1):** Removed non-topical keywords (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `pdfkeywords` in `paper/main.tex`; added `www.transoperability.org` alongside `www.transoperability.com` on Page 1; removed the own-version DOI line and `\nolinkurl`, retaining baseline Zenodo DOIs (`v1.0.1`: `10.5281/zenodo.25635555`, `v1.0.0`: `10.5281/zenodo.25607042`) and Concept DOI (`10.5281/zenodo.25607041`).
- **CLI flag documentation consistency (Must-Fix 2):** Replaced placeholder flag text with the former short negative-control flag and `NEGATIVE_CONTROL detected=2/2` across `README.md`, `CHANGELOG.md`, and `paper/main.tex` to match `code/verify_mof_osmotic.py`.
- **Table 1 condition precision (Must-Fix 3):** Updated the two-extremum row of Table 1 to `Two extrema; triple transition also needs $B_v > 0$`.
- **Positive-work breathing ceiling Proposition (Recommended):** Added Proposition 5 giving the exact closed form $B_v(r, m) = \ln(1 + r x_{\max}) - m\ln(1 + x_{\max}) + v x_{\max}$ for $0 < v < v_{\mathrm{crit}}$ (sign verified directly against Eq. (2) $\Psi(x) = \varphi + vx - m\ln(1+x) + \ln(1+rx)$, yielding $dB_v/dv = +x_{\max} > 0$) with witnesses at $(4, 5, 9/8)$ and $(2, 3, 0.01)$.
- **Citation metadata:** Updated `CITATION.cff` to `type: article`, version `1.0.2`, date `2026-12-26`, referencing baseline Zenodo records without asserting an unminted own-version DOI.

## 1.0.1 (2026-12-25)
- **Theorem 1 attribution (MF1):** Explicitly attributed the $v = 0$ breathing ceiling $B(r, m)$ to Coudert et al. (2008, *J. Am. Chem. Soc.* 130, 14294–14302, Eq. (14)); narrowed Abstract and Remark claims accordingly.
- **Theorem 2 proof completion (MF2):** Completed the $w > (\sqrt{m}+1)^2$ sign proof showing $B > 0$ via $\frac{r-1}{r+1}(m-1) < (\sqrt{m}+1)^2$, and specified that the no-gate-opening clause requires $\varphi > 0$.
- **Theorem 3 attribution and proof completion (MF3):** Added `Coudert2010` (*Phys. Chem. Chem. Phys.* 12, 10904–10913, DOI `10.1039/c003434g`); narrowed Abstract to the equal-saturation competitive Langmuir special case; explicitly assumed strictly positive affinities and proved $r_B < r_* < r_A$ before concluding $dr_{\mathrm{eff}}/dy > 0$ and $y_{\mathrm{crit}} \in (0,1)$.
- **Verifier hardening (MF4):** Added strict CLI argument validation (exit `2` on unknown flags) and the former short negative-control flag negative-control checks (`NEGATIVE_CONTROL detected=2/2`); narrowed Table 1 caption/header from "certified" to witness point-check scope.
- **Packaging and metadata (MF5):** Added `README.md`, `CHANGELOG.md`, and `CITATION.cff`; removed non-topical keywords from visible Keywords; removed stale baseline remark phrase.

## 1.0.0 (2026-12-13)
- Initial Zenodo baseline release (`10.5281/zenodo.25607042`).
