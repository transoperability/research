# Averaging Two Estimators Under Correlated Errors

This package accompanies the paper:

- **Title:** Averaging Two Estimators Under Correlated Errors: Cross-Moment Bounds and Additive Error-Chain Growth
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, www.transoperability.com · www.transoperability.org, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.4
- **Date:** December 26, 2026
- **Concept DOI:** `doi:10.5281/zenodo.25522269`
- **Previous public version (1.0.3):** `doi:10.5281/zenodo.25633768`
- **Earlier public versions:** `1.0.2` (`doi:10.5281/zenodo.25616222`), `1.0.1` (`doi:10.5281/zenodo.25546466`), `1.0.0` (`doi:10.5281/zenodo.25522270`)

## Contents

- `main.pdf`: Compiled PDF manuscript
- `main.tex`: LaTeX source
- `verify_cross_moment.py`: Pure standard-library exact rational verifier (`fractions.Fraction`, read and print only, with `--negative` mutation check)
- `CITATION.cff`: Citation metadata (`type: article`)
- `CHANGELOG.md`: Revision history
- `RUN_RECORD.md`: Build and verification record
- `SHA256SUMS`: SHA-256 checksums for all package files

## Verification

Run the verifier with standard-library isolation:

```bash
python3 -I -S -B -W error verify_cross_moment.py
python3 -I -S -B -O -W error verify_cross_moment.py
python3 -I -S -B -W error verify_cross_moment.py --negative
```

Both standard modes exit with code `0` and print identical output confirming all `625` two-point error pairs (`392` interior, `208` boundary, `25` degenerate), `12,600` rational grid checks, `600` general penalty-identity checks (Eq. `pen-gen`), `392` interior closed-form penalty checks (Eq. `pen-int`), the shared-noise counterexample `(a,b,c)=(1,4,2) -> R(1/5)=36/25`, and the `t=2,3` additive chain extremes. The boundary-penalty corollary, sharpness construction, and monotonicity remark are proved analytically and are not covered by the script. `--negative` injects three algebraic mutations, confirms all three are caught, and exits with code `1`. Unrecognized flags exit with code `2`.

Concept record: https://doi.org/10.5281/zenodo.25522269

Previous public version (1.0.3): https://doi.org/10.5281/zenodo.25633768

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639443
