# Mixed-Parity and Partial-Coupling Tanaka Prolongation of Multi-Chain Nilpotent Lie Algebras (v1.0.2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25548325
Earlier version (v1.0.0): https://doi.org/10.5281/zenodo.25311163
Baseline Concept DOI: https://doi.org/10.5281/zenodo.25066510

Version 1.0.2 incorporates corrections from a post-release review of v1.0.1; see `CHANGELOG.md` for details.

## Contents

- `main.pdf` — compiled manuscript (US Letter).
- `main.tex` — LaTeX source.
- `verify_mixed_parity_prolongation_20261215.py` — pure-rational (`fractions.Fraction`, stdlib only) verification script checking `23` checks on `13` configurations.
- `CITATION.cff` — citation metadata.
- `CHANGELOG.md` — version history.
- `SHA256SUMS` — SHA-256 checksums of all other files in this package.

## Reproduction

```bash
python3 -I -B verify_mixed_parity_prolongation_20261215.py
python3 -I -B -O verify_mixed_parity_prolongation_20261215.py
```

Both commands print identical output (`OVERALL: ALL_PASS`) with zero floats, zero asserts, zero division operators, zero `try` blocks, and zero `eval`/`exec` calls. All three negative controls run automatically in-process; the script does not accept a `--negative` CLI flag.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602244
