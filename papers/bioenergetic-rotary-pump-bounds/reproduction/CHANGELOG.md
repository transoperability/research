# Changelog

## 1.0.1 (2026-12-26)
- Follow-up polish: removed house/internal tokens from printed Keywords line to match `pdfkeywords`, added `www.transoperability.org` to the page-1 author block, and replaced `\nolinkurl` with plain `\href` link text.
- Added uniqueness proof to Theorem `thm:hermite` from the zero sets of $f - Q_l$ and $Q_u - f$ on $[1,4]$ and the two moment constraints.
- Added Version `1.0.1` and Concept DOI (`10.5281/zenodo.25621089`) to the manuscript header; pointed to prior version v1.0.0 (`10.5281/zenodo.25621090`) rather than stamping an own-version DOI.
- Added the closed-form maximum-power efficiency identity $\eta(1/2) = \eta_{\max}/(1+\eta_{\max}^2)$ to the slip-coupled theorem and proof.
- Cited the classical Chebyshev--Markov moment-problem lineage in the Hermite section and refined the pump ceiling wording to "supremum, approached as $x \to \infty$ at $u = b/a$".
- Aligned the abstract author reference ("Boyer, Abrahams et al., and Skou") with the bibliography, cleaned `pdfkeywords`, and added `CITATION.cff` and `CHANGELOG.md`.
- Added strict unknown-CLI-flag rejection (`exit 2`) and a `--mutate` negative control (`exit 1`) to `verification/verify.py`.

## 1.0.0 (2026-12-15)
- Initial release (`10.5281/zenodo.25621090`).
