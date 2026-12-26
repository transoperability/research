# RUN RECORD — Asymmetric Multi-Negative GCD Collapse, Frobenius Absorption, and Global U-ary Packing for Composite Moduli on the Lorentz Cut-Cone Boundary

- **Version**: 1.0.3
- **Concept DOI**: `doi:10.5281/zenodo.25443923`
- **Previous version (v1.0.2)**: `doi:10.5281/zenodo.25544491`
- **Date**: December 2026
- **Update trigger**: Post-release review

## 1. LaTeX Build
- **Command**: `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 passes)
- **Output**: `asymmetric-multinegative-gcd-collapse_1.0.3.pdf`
- **Pages**: 9 (A4, `595.276 x 841.89 pts`)
- **Warnings / Overfull / Underfull boxes**: 0

## 2. Exact Rational Verifier
- **Script**: `verify_asymm_multigcd.py` (byte-identical to v1.0.2; SHA-256 `2166040c65e0acff8427de52680ca839e85ce0a9725a56bcbb0a51ef292c95b2`)
- **Imports**: `fractions`, `sys` (standard library only; 0 floats; 0 `assert` statements)
- **Normal mode**: `python3 -I -S -B verify_asymm_multigcd.py` -> exit `0`, empty stderr
  - stdout: `ALL_CHECKS_PASSED: total_checks=102, full_rank_dets=31, sumsets=17, negative_controls=195, max_dim=131`
- **Optimized mode**: `python3 -I -S -B -O verify_asymm_multigcd.py` -> exit `0`, empty stderr, byte-identical stdout
- **Negative-control mode**: `python3 -I -S -B verify_asymm_multigcd.py --negative` -> exit `2`, empty stderr
  - stdout: `NEGATIVE_CONTROL_TRIGGERED: T=100 not divisible by G=3 for q=(15, 21)`

## 3. Archive Integrity
- **Archive**: `asymmetric-multi-negative-gcd-collapse-frobenius-reproduction-1.0.3.zip`
- **Single top-level directory**: `asymmetric-multinegative-gcd-collapse_1.0.3/`
- **SHA-256 verification**: `sha256sum -c SHA256SUMS.txt` (all 8 payload files OK)

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25648153
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
