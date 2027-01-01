# Hilbert Elasticity under Gross Substitutability and Two-Good CES Tatonnement (v1.0.4)

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**ORCID:** 0009-0007-6512-3326  
**Website:** https://www.transoperability.com  
**Date:** January 1, 2027  
**Version:** 1.0.4 (supersedes v1.0.3, v1.0.2 at https://doi.org/10.5281/zenodo.25833328, v1.0.1 at https://doi.org/10.5281/zenodo.25829761, and v1.0.0 at https://doi.org/10.5281/zenodo.25818287; concept DOI 10.5281/zenodo.25818286)  
**Keywords:** Hilbert elasticity; gross substitutability; CES exchange economy; tatonnement; universal gravity; B2AGI; Transoperability; Theory of Transoperability; ToT

## Reproduction

Run the standalone exact integer/rational verifier with no arguments:

```bash
python3 -I -S -B -W error verify.py
python3 -I -S -B -O -W error verify.py
```

Both modes produce identical stdout (374 bytes, SHA-256 `61e4c7b1790014864e124341b47f92c124d68919a3d9ea43b86d7a31f9c80f71`) with exit code 0 and 0-byte stderr. Negative controls (`--negative 1` through `--negative 4`) each exit with code 1; any other arguments (including `--negative 99`, `--negative x`, or `--bogus`) exit with code 2.

## Contents

- `hilbert-elasticity-gs-ces-gravity-1.0.4.pdf` (176204 bytes, 6 pp. A4, SHA-256 `ab5feadcb9ef340893b118d5eac5200d9e5251c060d669afd3deb7312cfcb26d`)
- `main.tex` (36953 bytes, SHA-256 `5d0761fb0571a838270e83a5411beeb1b52cfe5381701f571541aad2bad0384b`)
- `verify.py` (13789 bytes, SHA-256 `3beb90d62c2f0740923279c1f1c4aae7af7881419e9c1e9ff401946672943e20`)
- `README.md`
- `CITATION.cff`
- `CHANGELOG.md`
- `RUN_RECORD.md`
- `SHA256SUMS` (root-relative checksum manifest)

## Target Reference

Zhigang Cao and Sijie Wang, *Hilbert Elasticity*, arXiv:2612.40982v1 [econ.TH] (24 December 2026).

## Use of AI tools.

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25864360
