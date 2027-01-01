# Sharp Finite-N Infidelity Bounds and Qubit Asymptotics for Port-Based State Exclusion

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)  
**Version:** 1.0.0  
**License:** CC-BY-4.0

## Contents

- `pbt-state-exclusion-sharp-bounds_1.0.0.pdf` — Compiled manuscript (PDF).
- `main.tex` — Standalone LaTeX source of the manuscript.
- `verify_pbt_exclusion_sharp_bounds.py` — Standalone pure-integer standard-library Python verifier (zero floats, zero `assert` statements, zero true division).
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.md` — Deterministic build and dual-mode verification record.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Verification

```bash
python3 -I -S -B -W error verify_pbt_exclusion_sharp_bounds.py
python3 -I -S -B -O -W error verify_pbt_exclusion_sharp_bounds.py
python3 -I -S -B -W error verify_pbt_exclusion_sharp_bounds.py --negative 1   # exits with code 1 (1..4)
python3 -I -S -B -W error verify_pbt_exclusion_sharp_bounds.py --bogus        # exits with code 2
sha256sum -c SHA256SUMS
```

## Build Parity

- Compiled manuscript: `pbt-state-exclusion-sharp-bounds_1.0.0.pdf` (7 pp., A4, 130557 bytes)
- `pbt-state-exclusion-sharp-bounds_1.0.0.pdf` SHA-256: `307922e4e7ec7867e8818356aafd4389459d5c1375fa5a8ace05dda1fa30d97a`
- `main.tex` SHA-256: `0b48e94ae1777fbcbaafccafeb7d902c627b184c57c177190f748d4fc50fce47`
- `verify_pbt_exclusion_sharp_bounds.py` SHA-256: `19c280af2710683eb672ccc8829b26b45d1ff6b0722299832c25e1ae7931e82b`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25852546
