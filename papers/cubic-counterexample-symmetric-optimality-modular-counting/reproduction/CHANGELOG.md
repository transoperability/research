# Changelog

## 1.0.2 (December 25, 2026)
- **Version, DOI, and header consistency:** Aligned `paper/main.tex`, `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `CHANGELOG.md` to `Version 1.0.2` (December 25, 2026), added `www.transoperability.org` alongside `www.transoperability.com` on page 1, used Concept DOI `10.5281/zenodo.25579258` (noting previous v1.0.1 `10.5281/zenodo.25622467`), and cleaned `pdfkeywords` to topical terms only.
- **Prior-art bibliography fix:** Added the recorded title of `aiXiv:2612.06095` ("Symmetry breaking in complex mod correlations: Fixed-angle cubic counterexamples and a power-of-two dichotomy").
- **Verifier exit-code enforcement:** Updated `code/check_independent_modular_correlation.py` to exit `1` if `ok4` or `bf` fails, and updated all three scripts (`verify_modular_correlation.py`, `verify_modular_correlation.c`, `check_independent_modular_correlation.py`) to reject unsupported CLI arguments with exit code `2`. Clarified `RUN_RECORD.md` negative-control invocation (`--negative 1`, `--negative 2`, `--negative 3`).
- **Self-contained power-of-two matching lower bound:** Proved $\lim_{n\to\infty} C_{2\pi/r}(S_{r/2}) = c(r)$ directly inside Section 5 via the DFT-$r$ mode $k = r - 1$, separating the $d \ge r/2$ hypothesis to the lower-bound/limit statement in Proposition 5.1 and the Abstract.
- **Clarity & scope refinements:** Added the degree-15 derivation of Family A and its dominant-mode gap note; qualified asymptotic ratios in the Abstract as floating-point dominant-mode evaluations; added the MOD3 (`0.6076951546`) and MOD5 (`0.8866092600`) failure ratios for $P_3$ in Open Questions; narrowed IPV23 Theorem 5 scope to $\phi \in [0,\pi/2]$ and clarified Section 8 wording; disclosed package-internal checks not used for paper claims (`ModularCorrelation.lean` `thm12`, extra MOD3 lines).

## 1.0.1 (December 24, 2026)
- Corrected DFT-4 coefficient-pattern upper bounds in Section 3, fixed $G_0(m)$ and $G_1(m)$ two-mode formulas and lower bound, added prior-art citation `aiXiv:2612.06095`, fixed power-of-two upper-bound proof and $r=4$ identity, defined Families A, B, and C, and added `--negative` to `check_independent_modular_correlation.py`.

## 1.0.0 (December 24, 2026)
- Initial release candidate refuting the cubic symmetric-optimality conjecture of Ivanov–Pavlovic–Viola (arXiv:2311.09370v1 §1.4.1) at MOD_7 via $P_3$ for every $n \ge 13$.
