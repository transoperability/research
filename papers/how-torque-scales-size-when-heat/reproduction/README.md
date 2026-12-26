# How torque scales with size when heat is the limit: a conditional 7/2 law

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
ORCID: https://orcid.org/0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Concept DOI: `10.5281/zenodo.25524400` · Previous versions: v1.0.2 (`10.5281/zenodo.25549230`), v1.0.1 (`10.5281/zenodo.25524401`)

## Contents

- `paper/main.pdf`: Compiled 6-page A4 manuscript.
- `paper/main.tex`: LaTeX source for the manuscript.
- `figures/scaling_and_duty.pdf`: Vector figure embedded in the manuscript.
- `figures/scaling_and_duty.png`: 300 DPI raster copy of the figure.
- `verification/verify_thermal_torque_scaling.py`: Stdlib-only, read-only exact rational verifier (`fractions.Fraction`, zero floats, zero asserts).
- `raw/make_figures.py`: Plotting script that reproduces `figures/scaling_and_duty.{pdf,png}` (shipped for reproducibility, not called by the verifier).
- `CITATION.cff`: Citation metadata.
- `RUN_RECORD.txt`: Exact verification commands, outputs, and build environment.
- `SHA256SUMS`: SHA-256 digests of all package files except itself.

## Reproduction

Run the read-only verifier under both normal and `-O` modes, and test the negative control:

```bash
python3 -I -B verification/verify_thermal_torque_scaling.py
python3 -I -B -O verification/verify_thermal_torque_scaling.py
python3 -I -B verification/verify_thermal_torque_scaling.py --negative
```

Both normal and `-O` runs print `PASS: scaling_identities=3125/3125 cost_cases=3000/3000 ties=24 worked_s4=OK (duty_x1=1/4 duty_x4=1 legacy_s2=1/256)` with exit code `0`. The `--negative` flag replaces $K_M^2 = B s^5$ with the unjustified assumption $K_M^2 = B s^2$ and exits with code `1`.


## Revision 1.0.1

- `raw/make_figures.py`: replaced `os` with `pathlib.Path`.
- `paper/main.tex`: added `doi:10.1016/0250-6874(89)87079-9` for Trimmer (1989) and tightened Abstract wording referencing Theorem 3.


## Revision 1.0.2 (post-release review)

- Proof of Theorem 3: explicitly separated the $\beta \ge 1$ case from the $\beta < 1$ case ($z = \min(X, 1/\beta)$) so both branch descriptions and the formula for $J(1)$ hold without exception.
- Figure 1 caption, panel (a): clarified that the *exponent* $7/2$ lies strictly between $3$ and $4$, whereas for $1 < s < 16$ the curve $\tau_{\mathrm{cont}} = s^{7/2}$ lies below both $s^4$ and $4s^3$ (matching $s^4$ at $s = 1$).
- Section 4 literature-search sentence: removed the phrase "against fixed-thickness families" since Theorem 2 covers the isotropic family only.
- Updated manuscript version header to Version 1.0.2 (23 December 2026) and cited previous version v1.0.1 (`doi:10.5281/zenodo.25524401`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25549230

## Revision 1.0.3 (post-release review)

- Added prior-art attribution to Hannaford, Marbot, Buttolo, Moreyra, and Venema (*Int. J. Robotics Research* 15(5), 1996, `doi:10.1177/027836499601500503`) in Abstract, Section 1, Section 4, and References; scoped novelty strictly to the combined package (duty-cycle bound, cooling-cost threshold at $c=\beta$, and exact-rational verification).
- Rewrote the $K_t(s) \propto s^2$ rationale in Assumption 1 to use pole-area flux linkage / back-EMF constant (and equivalent fixed-$J$ check).
- Upgraded `verification/verify_thermal_torque_scaling.py` to check full argmin sets (equality on $[1,z]$ at $c=\beta$, uniqueness elsewhere) and peak infeasibility at $s > P/A$.
- Added size-dependent convection $h(s)$ and Hannaford empirical discrepancy ($U \propto D^{-0.6}$) to Limitations, refined Theorem 1 wording ("continuous torque at the average copper-loss budget"), added $s \le P/A$ and $\beta < 1, X > 1$ qualifiers, cleaned `pdfkeywords`, and added `https://www.transoperability.org/`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602507
