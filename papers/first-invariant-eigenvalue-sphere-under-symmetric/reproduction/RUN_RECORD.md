# Run Record

Date: 2026-12-26
Version: 1.0.0 (initial release candidate)

## Deterministic Verification Record (1.0.0)

- Paper PDF: `paper/main.pdf` (8 pages A4, 381,658 bytes, SHA-256 `db43daab9c45a03e17ed1079ed2d1de4970d94163b42ad48d33ebb9878d87762`; `pdflatex` 3 passes, 0 errors, 0 warnings, 0 overfull boxes, `pdftotext -bbox` max `xMax=533.62` on width `595.28`, 0 overflows)
- Author header on p. 1: `Henry Chan Jung`, `B2AGI · TRANSOPERABILITY`, both `https://www.transoperability.com/` and `https://www.transoperability.org/`, single `ORCID 0009-0007-6512-3326`, `December 26, 2026 · Version 1.0.0` (no own-version DOI line)
- `pdfinfo`: `Author: Henry Chan Jung`; `Keywords: invariant spherical eigenvalue, alternating groups, symmetric groups, classical Weyl groups, spherical designs, harmonic polynomials, involution quartics, exact arithmetic verification`
- `scripts/independent_check.py 13 8` (`-I -B` vs `-I -B -O`): `DIFF=0`, `ALL CHECKS PASS` (`transposition quartic, 3<=d<=9: shapes = 77`; `double transposition quartic, 10<=d<=17: self-conjugate shapes = 27`; exact Molien series for $A_5, A_6, A_9$; exact $\kappa$ histograms for $S_d, A_d$ ($d \le 13$) and $B_d, D_d$ ($d \le 8$)).
- `lean/ArithmeticLemmas.lean`: integer identities and inequalities only (representations, characters, and spherical averages are not formalized); not compiled in this environment because the Lean 4 CLI is unavailable.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25641868
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
