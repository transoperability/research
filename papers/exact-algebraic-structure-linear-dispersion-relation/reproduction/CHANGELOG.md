# Changelog

## Version 1.0.5 (2026-12-25)

Revision following post-release review of version 1.0.4 (`doi:10.5281/zenodo.25607203`; Concept DOI `10.5281/zenodo.25580788`; verifiers and Lean file unchanged from v1.0.3–v1.0.4):

- **Version history & DOI attribution (`main.tex`, `README.md`, `CHANGELOG.md`):** Recorded `1.0.2` explicitly as an unpublished internal review draft superseded by `1.0.3` (`10.5281/zenodo.25587563`), corrected the `v1.0.3` changelog attribution so `10.5281/zenodo.25585350` attaches strictly to `v1.0.1`, removed duplicate trailing DOI lines in `README.md`, and confirmed live `v1.0.4` metadata matches the manuscript title.
- **Page 1 URL & PDF metadata hygiene (`main.tex`, `CITATION.cff`):** Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` in the Page 1 author block; cleaned `pdfkeywords` to match `CITATION.cff` (removing affiliation/brand tokens); set `CITATION.cff` `version: "1.0.5"` and pending placeholder `doi: "10.5281/zenodo.25617396"`.
- **Precision refinements (`main.tex`):** Specified Yang's length scales `l_c = 10 km` and `l_grav = 8,700 km` for the illustrative `lambda_S`, `lambda_L` conversion in Section 1; added the upper-bound `Phi(u) > 0` / `Phi(sqrt(mu/epsilon)-1) = 0` argument to Theorem 3.1(1)'s proof; narrowed the `Lambda_ref^2` sentence in Section 3 to compare against the illustrative threshold `Lambda_crit^2 = 1/4`.

## Version 1.0.4 (2026-12-24)

Revision following post-release review of version 1.0.3 (`doi:10.5281/zenodo.25587563`; Concept DOI `10.5281/zenodo.25580788`; verifiers and Lean file unchanged from v1.0.3):

- **Section 1, scope item 3 (`main.tex`):** Corrected the rounded long-wave cutoff for the illustrative benchmark from `lambda_L approx 3.8 x 10^4 km` to `lambda_L approx 3.7 x 10^4 km` (computed from the paper's own parameters: `37,240 km` for `l_grav = 8,640 km` and `37,499 km` for `l_grav = 8,700 km`).
- **Header & metadata hygiene:** Added `https://www.transoperability.org/` to Page 1, bumped version to `1.0.4`, listed previous version `1.0.3` (`10.5281/zenodo.25587563`) alongside `1.0.1` and `1.0.0`, removed the standalone `v1.0.3` DOI banner below the title block, cleaned `pdfkeywords`, set `CITATION.cff` placeholder DOI (`10.5281/zenodo.25607203`), and regenerated `main.pdf` and `SHA256SUMS`.

## Version 1.0.3 (2026-12-24)

Revision following post-release review of version 1.0.1 (`doi:10.5281/zenodo.25585350`) and unpublished internal review draft 1.0.2 (Concept DOI `10.5281/zenodo.25580788`):

- **Theorem 2.1(3) and proof:** Stated explicitly that for `M_hat < 0`, every real root `sigma >= 0` satisfies `sigma < sigma_* := (|M_hat| - epsilon)/tau_CD`, and consequently if `sigma_* > 0` every real root satisfies `sigma < sigma_*` whereas if `sigma_* <= 0` there is no real root `sigma >= 0`.
- **Abstract:** Scoped the `sigma < sigma_*` clause explicitly to `M_hat < 0` and every nonnegative real root (in particular every growing mode).
- **Remark 4.2:** Replaced the inaccurate leading-order recipe with the exact elimination using the dispersion relation Eq. (2) (`epsilon_tilde = mu(1+u)^{-2} - (Lambda_tilde^2/u)[epsilon_tilde + (1+u)^{-2} B_tilde_0]`) inserted into the stationarity condition from Eq. (15) to yield `u^2 = Lambda_tilde^2 B_tilde / (2 mu)` at order `Lambda_tilde`, without claiming error bounds.
- **Version metadata and layout:** Synchronized version `1.0.3` across `main.tex`, `README.md`, `CITATION.cff`, and the top folder `moist-shallow-water-linear-1.0.3/`; adjusted line breaking for the canonical replay digest.

## Version 1.0.2 (2026-12-24)

Revision following post-release review of version 1.0.1 (`doi:10.5281/zenodo.25585350`; Concept DOI `10.5281/zenodo.25580788`):

- **Theorem 1(3) & Abstract (CRITICAL scope narrowing):** Narrowed `"every real root"` to `"every nonnegative real root — in particular the growing mode"` and stated explicitly that negative real roots are not bounded by `sigma_*` in general.
- **Theorem 1(2) & Corollary 1 (Routh-Hurwitz & sharpened bound):** Added the neutral `a_0 = 0` boundary case to Theorem 1(2), cited Routh (1877) and Hurwitz (1895), and added the wavenumber-dependent Corollary giving `sigma < |M_hat|/(tau_CD (1+u)^2) - 1/tau_q <= sigma_*` for every real root `sigma >= 0`.
- **Theorem 3 & README (domain & Lean replay):** Explicitly stated `M_hat = -mu` (reading `mu := -M_hat` with sign) and `sigma not in {-r_u, -r_r, -r_q}` (polynomial extension across those three points) in Theorem 3, and added `lean src/MoistShallowWaterLinear.lean` to `README.md` with an honest disclosure that the Lean CLI is absent in the packaging environment.
- **Version metadata & verifier CLI:** Synchronized version `1.0.2`, Concept DOI `10.5281/zenodo.25580788`, and prior versions `1.0.1` (`25585350`) and `1.0.0` (`25580789`) across `main.tex`, `README.md`, `CITATION.cff` (`CC-BY-4.0`), and the clean top folder `moist-shallow-water-linear-1.0.2/`. Updated `src/check_independent_moist_shallow_water.py` so `--mutate` values outside `{1, 2, 3}` exit with code `2`.

## Version 1.0.1 (2026-12-24)

- Updated metadata/DOI references and `src/moist_shallow_water_exact_checks.py` AST float-literal check; mathematical text unchanged from `1.0.0`.

## Version 1.0.0 (2026-12-24)

- Initial release presenting the exact algebraic structure of Yang's linear dispersion relation (`arXiv:2612.35762v1`, Eq. (14) / Eq. S19).
