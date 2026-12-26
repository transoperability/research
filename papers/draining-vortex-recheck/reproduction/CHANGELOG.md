# Changelog

## 1.0.3 (2026-12-26)

- **Author block, PDF metadata, and page-1 header (actually applied in `paper/paper.tex`)**:
  Added `www.transoperability.org` alongside `www.transoperability.com` in the
  author block; removed `B2AGI, Transoperability, Theory of Transoperability, ToT`
  from `\hypersetup{pdfkeywords={...}}`; removed `\nolinkurl` and omitted the
  unminted version DOI line on page 1; updated the previous-version pointer to
  v1.0.2 (`10.5281/zenodo.25634894`) while retaining Concept DOI
  `10.5281/zenodo.25617818`. Verified against `pdfinfo` and page-1 text extraction.
- **Run record cleanup (`RUN_RECORD.md`)**: Updated previous-version pointer to
  v1.0.2 (`10.5281/zenodo.25634894`) and removed duplicate release-build blocks.
- **Section 3 (closed-form boundary branches and endpoint behavior)**: Added
  explicit formulas for $x_{\pm}(\xi)$ and $\rho_{\pm}(\xi)$ along with the
  endpoint limits at $\xi_A^+$, $\xi_C$, and $\xi_D$.
- **Section 4 (Proposition 2: strict positivity $K > 0$ on the admissibility boundary)**:
  Added the exact linear reduction of $K(\xi, x)$ modulo the boundary quadratic
  and the Sturm-certified proof that $p_5(\xi) < 0$ and $p_6(\xi) > 0$ on
  $[3/5, 3/4]$, establishing $K > 0$ at every boundary point. Endpoint values
  $K(\xi_C, 0) = -21 + 3\sqrt{105} \approx 9.7409$ and
  $K(\xi_D, x_D) \approx 16.9800$ are noted as numerical observations (global
  infimum remains open).
- **Unchanged verification scripts**: All Python and Lean files in
  `verification/` are byte-identical to v1.0.2.

## 1.0.2 (2026-12-26)

- **Author block and PDF metadata (actually applied in `paper/paper.tex`)**:
  Replaced the duplicated `www.transoperability.com` line in the author block
  with `www.transoperability.com · www.transoperability.org`, and removed
  `B2AGI, Transoperability, Theory of Transoperability, ToT` from
  `\hypersetup{pdfkeywords={...}}` (previously recorded in 1.0.1 changelog
  before being applied to `paper.tex`).
- **Zenodo metadata**: Removed `\nolinkurl` formatting and updated the
  previous-version pointer to v1.0.1 (`10.5281/zenodo.25631884`); Concept DOI
  remains `10.5281/zenodo.25617818`. No unminted version DOI is printed in
  1.0.2.
- **Section 5 verification scope wording**: Narrowed the description of
  `verification/check_independent_draining_vortex.py` check C3 to state that it
  proves the algebraic identity behind the dry-edge equivalence, while the link
  to Eq. (10) of Nazari (2026) is established by the hand proof in Section 2.
- **Unchanged verification scripts**: All Python and Lean files in
  `verification/` are byte-identical to v1.0.1.

## 1.0.1 (2026-12-25)

- **Abstract (4) and Section 5 curvature formula**: Restored the missing factor
  of `g` in the abstract (`r_h^2 G''(r_h)/(g h_*) = -K/3`) and explicitly noted
  that both verification scripts evaluate the curvature identity in units
  `g = 1`.
- **Worked example rounding (`xi = 73/100`)**: Corrected the decimal rounding of
  the two radius-ratio roots from `rho_- ≈ 0.021, rho_+ ≈ 0.386` to
  `rho_- ≈ 0.022, rho_+ ≈ 0.381` (exact values `0.021629` and `0.380729`).
- **Section 2 units and derivation**: Stated dimensionless units
  `g = r_2 = q_inf = 1` explicitly and added the intermediate derivation
  `R_1 = (r_h/(r_2-r_1)) P'(xi)/P(xi) = (x+xi) P'(xi)/P(xi)` with `P(xi) > 0`
  on `(0,1)`.
- **Bibliography**: Corrected the title, journal, volume, article number, and
  year of Churilov and Stepanyants (*Phys. Rev. Fluids* **4**, 034704, 2019).
- **Author block and PDF metadata**: Removed the duplicate domain line and
  listed both `www.transoperability.com` and `www.transoperability.org`; added
  `T1`/`lmodern` font encoding, topical `pdfkeywords`, Concept DOI
  `10.5281/zenodo.25617818`, and prior version DOI `10.5281/zenodo.25617819`.
- **Independent checker mutation guard**: Restricted `--mutate` in
  `verification/check_independent_draining_vortex.py` to `1..5` so invalid IDs
  (such as `--mutate 9`) exit with status `2` instead of `0`.
- **Clarifications**: Qualified unverified companion-code remarks in the
  abstract, Section 1, and Section 2; restricted `kappa^2 = c_h^2 K/(4 r_h^2)`
  to `K > 0` in Section 4; noted `s ≈ 2.948 > 2.546` at `rho = 4/5, xi_h = 1/2`;
  stated primary category `physics.flu-dyn` in Section 1; replaced "lies
  strictly in" with "satisfies" for the half-open window in the abstract;
  specified the exact substantive row count (`12`, or `11` excluding the
  synthetic negative gate) for the companion verifier in Section 5.
