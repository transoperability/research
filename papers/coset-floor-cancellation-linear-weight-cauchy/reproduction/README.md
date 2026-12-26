# Correction and Algebraic Sieve Record for Coset-Floor Cancellation in Linear-Weight Cauchy–Schwarz Sieves

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Websites:** https://b2agi.com/ · https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.3 (December 26, 2026)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25397191
- **Supersedes:** v1.0.2 (https://doi.org/10.5281/zenodo.25643618), v1.0.1 (https://doi.org/10.5281/zenodo.25641250), v1.0.0 (https://doi.org/10.5281/zenodo.25397192)
- **License:** CC BY 4.0

## Archive Contents

- `coset-floor-cancellation-correction-1.0.3.pdf` — Compiled correction manuscript (6 pages, A4, `pdfTeX-1.40.24`, 281229 bytes, SHA-256 `c4b9665c22f020a7d4474411c878aecc9eac70157221c88281c0b8b2911960b3`).
- `main.tex` — Complete LaTeX source for the manuscript.
- `verification/verify_coset_floor_even_wall.py` — Standalone pure-integer Python verifier (78 checks: 8 counterexample checks + 70 algebraic sieve identities; stdout 302 bytes, SHA-256 `54fb13969b4efde9c0889fd377e7ebf6cb2084c2e4f0587a07fbc341bfb2b1ee`).
- `CITATION.cff` — Machine-readable citation metadata.
- `REPRODUCE.md` — Exact deterministic build and verification commands.
- `CHANGELOG.md` — Version history from v1.0.0 through v1.0.3.
- `RUN_RECORD.txt` — Recorded build environment, tool versions, and verification summary.
- `manifest.json` — Machine-readable file inventory with exact byte sizes and SHA-256 digests.
- `SHA256SUMS.txt` — SHA-256 checksums for all archived files.

## Quick Verification

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_coset_floor_even_wall.py
python3 -I -S -B -O -W error verification/verify_coset_floor_even_wall.py
python3 -I -S -B -W error verification/verify_coset_floor_even_wall.py --negative
python3 -I -S -B -W error verification/verify_coset_floor_even_wall.py --mutate
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25647543
