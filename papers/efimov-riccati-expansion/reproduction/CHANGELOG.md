# Changelog

## 1.0.2 (2026-12-24)

Edits applied following post-release review (Python verifiers and Lean file unchanged from v1.0.1):

- **Corollary 3 (`Table I` ratios)**: Replaced the earlier statement attributing a `1.1e-8` discrepancy to a source-table mismatch with the verified rounding account: the values of `rho_4`, `rho_5`, `rho_6` formed from the nine-decimal Table I entries of Wang (2026) differ by at most `1.0e-8`, which is accounted for by the rounding of `C_2,...,C_6`, and each entry agrees with `C_2 u^{n-2} g_{n-1}(v)` to all nine printed decimals.
- **Header and metadata hygiene**: Updated version to `1.0.2` across `main.tex`, `CITATION.cff`, `README.md`, and `RUN_RECORD.md` (which previously listed `1.0.0`), added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on Page 1, listed both previous versions (`v1.0.1`: `10.5281/zenodo.25590839`; `v1.0.0`: `10.5281/zenodo.25586956`) under Concept DOI `10.5281/zenodo.25586955`, removed the standalone v1.0.1 DOI banner under the title, replaced `Lagrange inversion` with `series reversion` in `pdfkeywords` and `CITATION.cff`, and removed affiliation/program tokens from `pdfkeywords`.
- **Reproducible build**: Recompiled `main.pdf` and regenerated `SHA256SUMS`.

## 1.0.1 (2026-12-24)

Edits applied following post-release review (Python verifiers and Lean file unchanged from v1.0.0):

- **Corollary 1 proof**: Fixed the derivative identity (`tan^2 z = d/dz tan z - 1`) and added the parity argument (`n === m (mod 2)`) showing the maximal `v`-degree is attained only for `m = 1` (odd `n`) or `m = 2` (even `n`).
- **Corollary 3 (`Table I` ratios)**: Replaced "within rounding" with recomputed values `rho_4 = 3.5034649713`, `rho_5 = 6.0069299426`, `rho_6 = 16.0311991489` and explicitly noted the discrepancy up to `1.1e-8` against the transcribed `Table I` entries.
- **Section 4 (Pole completeness & `y(theta)`)**: Rewrote `G(y) = sin(beta y) / (beta cos(beta y) - sin(beta y))` to show `tan` poles are removable, noted the next-pole Darboux correction `-(R/|y_-|)^11 approx -0.00685`, and defined `y(theta) = u theta^2 ln theta` in the main text.
- **Section 5 (`b_4, b_5` scope & reversion wording)**: Explicitly stated the leading-logarithm truncation of `ln b = ln eps + ln(S tau)`, referenced `S, A, P` in Wang Eqs. 37--38c, and replaced "bivariate Lagrange inversion" with "series reversion in X (with mu as a parameter)".
- **Verification & Acknowledgments**: Removed the undefined `psi` reference from Section 6, noted that `check_independent_efimov.py` checks on Eqs. (42), (58), (60), and (64)--(66) are source checks outside the note's claims, thanked Zipeng Wang (`arXiv:2612.35019v1`) in Acknowledgments, added Concept DOI `10.5281/zenodo.25586955` and previous v1.0.0 DOI `10.5281/zenodo.25586956`, and updated `CITATION.cff`, `README.md`, and `SHA256SUMS`.

## Version 1.0.0
- Initial release following post-release review preparation.
- Exact rational polynomials `g_6`, `g_7`, `g_8` from Eq. (S38) of Wang (arXiv:2612.35019v1), reproducing `C_7 = -1.57193576204` and giving `C_8 = -1.38967865` and `C_9 = -1.09777630`.
- Corollaries of (S37)-(S38): tangent-number leading coefficients, boundary evaluations at `v = 0, 1/6, 1/3`, and four `v`-eliminated polynomial relations.
- Pole radius `R = arctan(beta)/beta` of the formal leading-logarithm sum `G(y)` (distinct from the full function Delta and from `theta_p`).
- Explicit fourth- and fifth-order leading-logarithm energy-inversion coefficients `b_4`, `b_5` and Catalan limit as `u -> 0`.
- Aligned `thm3b` docstring in `EfimovRiccati.lean` with the proved conjunctions.
