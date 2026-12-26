# Run Record — Version 1.0.2

- **Title**: Cross-Closure Digraph Acyclicity and the Exact 1/8 Asymptotic Constant for Tri-Level Numerical Semigroups
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version**: 1.0.2 (December 2026)
- **Previous version**: `doi:10.5281/zenodo.25551018` (v1.0.1; concept `doi:10.5281/zenodo.25526547`)

## Build & PDF Audit

- Compiler: `pdflatex` (3 passes, `-interaction=nonstopmode -halt-on-error`)
- Warnings / Overfull / Underfull boxes: `0`
- Output PDF: `trilevel18_1.0.2.pdf`
- Pages: `14` (A4, `595.276 x 841.89 pts`)
- PDF size: `532,149` bytes
- PDF SHA-256: `5fa858a68d6ed30067e34f1abbd9e50b97a5544612eaf6706e70454f33f11e29`

## Verification Summary (`verify_trilevel18.py`)

- AST audit: `floats=0`, `float_calls=0`, `asserts=0` (pure integer and `fractions.Fraction`, Python 3.9+ stdlib only)
- `python3 -I -S -B -W error verify_trilevel18.py`: exit `0`, empty stderr, stdout SHA-256 `5c250ae5aa3d88ad725a82ccdd2912720fa4e7667d4baa571d5d4d481c0dfb38`
- `python3 -I -S -B -O -W error verify_trilevel18.py`: exit `0`, empty stderr, byte-identical stdout
- `python3 -I -S -B -W error verify_trilevel18.py --full`: exit `0`, empty stderr (88,560 triples, 4,106 semigroups of genus 1..14, 2,835 lower-tri-level, 1,723 full tri-level, 3,686 optimal-center audits, m0=20..63 optimal-center audit, 7 height-4 rows, 16 Sidon rows)
- `python3 -I -S -B -W error verify_trilevel18.py --negative`: exit `2` (all 4 adversarial traps triggered)

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25648797
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
