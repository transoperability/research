# Changelog

## Version 1.0.2 (2026-12-26)

- **Remark 1 Landau expansion constant term**: Corrected the vertical-ray expansion along $a = 3, \gamma = 25 + \delta$ to include the exact constant shift $12 + \frac{2\delta}{5}$.
- **Figure 1 coordinates and clipping**: Recomputed all panel (a) and panel (b) TikZ coordinates directly from exact rational formulas (fixing panel (b) points at $\gamma = 145, s = 6$ and $\gamma = 65, s = 4$, aligning $s_{\mathrm{fold}} = 43/10$, and adding a dashed top-clip indicator and continuation arrow on panel (a) so the Phase III wedge clearly extends to $\gamma \to \infty$ as $a \to 4^-$).
- **Theorem 3 proof**: Added the exact inflection-point note for $\gamma_{\mathrm{fold}}''(a) = 432(12 - a^2)/a^5$ at $a = 2\sqrt{3}$ ($\gamma_{\mathrm{fold}}(2\sqrt{3}) = 24\sqrt{3}$).
- **Abstract (ii)**: Added the explicit Phase III concentration window ($\gamma_{\mathrm{fold}}(a) < \gamma < \gamma_c(a)$ for $3 < a < 4$) to match Theorem 2(b) verbatim.
- **Metadata and archive hygiene**: Unified author URLs across `main.tex`, `README.md`, and `CITATION.cff` (`b2agi.com`, `www.transoperability.com`, `www.transoperability.org`), aligned topical keywords identically between PDF metadata, page-1 Keywords, and `CITATION.cff`, and rebuilt `manifest.json` and `SHA256SUMS.txt` directly from final compiled artifacts.

## Version 1.0.1 (`10.5281/zenodo.25644859`)

- Clarified Theorem 2(b) window condition for $3 < a < 4$, Theorem 1(b) unattained infimum wording, Theorem 3(a) uniqueness domain ($a \ge 3$), and Phase I/II boundary partition along $\gamma = \gamma_c(a)$.

## Version 1.0.0 (`10.5281/zenodo.25640403`)

- Initial release of exact water-autoionization tricriticality theorems and 478-check pure-rational verifier.
