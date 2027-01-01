# Coupled-Dinkelbach Regret, Integrality Gaps, and Cascade Reversal in Recalibrated Routing

**Version:** 1.0.3 (January 1, 2027)
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)
**Concept DOI:** `10.5281/zenodo.25848580`
**Previous version DOI (v1.0.1):** `10.5281/zenodo.25853594`
**Prior version:** v1.0.0 (`10.5281/zenodo.25848581`)

## Archive Integrity (this candidate)
- `paper/main.pdf`: `5` pages, A4 (`595.276 x 841.89 pts`), `518461` bytes, SHA-256 `cb67a3cc93ebd2779c8aa245f7e95ad9a3668d771f00491c5569063fc1d7fab4`
- `paper/main.tex`: `26799` bytes, SHA-256 `b566fa3da905776e0999c0288ab14b55ac8f68be9f8899484d6094522aefc8a3`
- `verify_vu_lei_2612_49041_recal_route.py`: SHA-256 `c6bd9fa2b123c716112b6133d4c2d078eb586a953077a431ca3825820ccfb536`
- `verify_vu_lei_2612_49041_recal_route.c`: ISO C99 verifier matching Python stdout byte-for-byte
- `vu_lei_2612_49041_recal_route_formal.lean`: pure-`Init` Lean 4 arithmetic fragments (22 declarations; Lean toolchain not installed on build host)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`

## Verification
```bash
python3 -I -B -W error verify_vu_lei_2612_49041_recal_route.py
python3 -I -B -O -W error verify_vu_lei_2612_49041_recal_route.py
```
Expected stdout SHA-256 (both modes): `728f7c9e845a01cfc32fa0efd0635abf7e68a4b03d4be9021f170b0603dc7d10`

Concept record (all versions): https://doi.org/10.5281/zenodo.25848580

## Build Checksums (v1.0.3)
- `paper/main.pdf` (5 pages, 138106 bytes): `196c7a93df9ab5865f5f61c2f29e624e59b35840c574ece587b7bfcfbbe79152`
- `paper/main.tex`: `1dce8c625e18e76d8a2dd9124bed105573915677b67db3a29ad383b7fcf04ba3`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25857900
