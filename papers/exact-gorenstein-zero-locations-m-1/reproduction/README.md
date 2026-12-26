# Exact Gorenstein Zero Locations, the m=1 Twin-Bump Law, and the Linear 4w+2 Midpoint Spike on the Bounded Branches of <x-d, x-w, ..., x+w> (Version 1.0.4)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
**Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
**Date:** December 25, 2026
**Concept DOI:** `doi:10.5281/zenodo.25468062`
**Previous public version (1.0.3):** `doi:10.5281/zenodo.25604543`
**Earlier public version (1.0.2):** `doi:10.5281/zenodo.25553680`
**Current archive (1.0.4):** version DOI pending assignment

This package contains the manuscript, LaTeX source, and exact pure-integer verification script for the bounded progression

  S_{w,2}(p, d) = <x - d, x - w, ..., x + w>,   x = p*d + 2,   d = 2 - w + 2*w*m  (m >= 1),

with even period T = d + w = 2*(w*m + 1).

## Revision Notes (1.0.3 -> 1.0.4)

Following post-release review of Version 1.0.3:
- **Bibliography and citations:** Updated `[HHS2020]` to `[HHS2021]` (*Semigroup Forum* 103 (2021), 550–566, `doi:10.1007/s00233-021-10205-x`, preprint `arXiv:2008.01428`), and added `[BF1997]`, `[Herzog1970]`, `[Kunz1970]`, and `[Watanabe1973]`, linking them to the corresponding names in Section 1.
- **Verifier CLI hardening and full-period Gate 3:** `verification/verify_gorenstein_zeros.py` now rejects unknown CLI flags with exit code `2` and a usage line on `stderr`, and Gate 3 sweeps the full period `1 <= k < T` (excluding the second Gorenstein zero `k = T_h`) for even `w in {2,4,6}` at `m = 1`.
- **Scope alignment:** Updated Theorem 2(1) to full period (`k != T_h`), narrowed Section 1 ("resolves the first three ... and gives the exact midpoint value for the fourth"), clarified Open Question 4 numerical examples as direct computation (not gated) with the complete set `k in {2,3,7,8}` at `(2,2)`, softened "10 independent gates" to "10 gates", framed motivating computations explicitly as uncertified, and dashed the midpoint-spike curve in Figure 1 with a "tested odd-w" label.
- **Metadata:** Removed non-domain keywords from `pdfkeywords`, updated header date/version to `December 25, 2026 · Version 1.0.4`, and noted the Concept DOI and prior versions.

## Contents

- `paper/main.pdf` — Typeset US Letter manuscript.
- `paper/main.tex` — Complete LaTeX source (including TikZ figure).
- `verification/verify_gorenstein_zeros.py` — Exact pure-integer Python standard-library verifier (`sys` only; zero floating-point arithmetic, zero division or modulo operators, zero `assert` statements; strict CLI flag checking).
- `SHA256SUMS` — SHA-256 digests of the package files.

## Reproducing the Verification

Run the verifier in both standard and optimized modes, and confirm byte-identical output with exit code `0` (`SUMMARY: 10/10 PASS`; each full run takes a few minutes because Gates 3, 9, and 10 sweep full periods):

    python3 -I -S -B -W error verification/verify_gorenstein_zeros.py
    python3 -I -S -B -O -W error verification/verify_gorenstein_zeros.py

Run the negative control and confirm exit code `1` with `SUMMARY: 0/10 PASS`:

    python3 -I -S -B -W error verification/verify_gorenstein_zeros.py --negative

Passing an unknown flag exits with code `2`:

    python3 -I -S -B verification/verify_gorenstein_zeros.py --bogus

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616909
