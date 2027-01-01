# Iterated Product-Grid Decoupling, Tree-Sum Gap Laws, and Constant-x Branch Collapse

Version: 1.0.1 (2027-01-01)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, www.transoperability.com)
Prior version DOI: 10.5281/zenodo.25422449
Concept DOI: 10.5281/zenodo.25422448

## Files and Checksums

- `main.pdf` (4 pages, A4): `5092e6b02f17426103a24f9fe1a2beecff8eeabc41b221f003bf4eb57b3089bb`
- `paper/main.tex`: `9138a55ee537ed4254f4c5ee4658cdbca7a65a270451a2aa128d12add78fc40c`
- `verification/verify_self_w2_p01_oq43.py`: `7adb0d3a505f2b831894a285c09afda1c8db42d5c8304bfa6bef37b44d3a39e3`

## Verification

Run from the archive root:

```
python3 -I -B -W error verification/verify_self_w2_p01_oq43.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq43.py
```

Both modes produce identical output (SHA-256 `9ffde7f44bed108600ad17df3d5d78bc084dc535aabd4c20634f3d8237890c46`):
`SUMMARY PASSED=6 FAILED=0 BIJ_CHECKS=2 COLLAPSE_CHECKS=3`.

Negative control: `--negative` alters the Suite 4 target gap from `30222` to `30223` and exits with code `1` (`SUMMARY PASSED=5 FAILED=1`). Unrecognized arguments exit with code `2`.

Suites 1-3 and 6 compute Apery sets and coordinate-envelope gaps directly from the definitions. Suites 4-5 evaluate the tree-sum and closed-form expressions at the exactly computed branch invariants rather than constructing `B_2` directly.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25859041
