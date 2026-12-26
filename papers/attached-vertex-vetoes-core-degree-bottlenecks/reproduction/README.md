# SELF-24763403-H47 (v1.0.1)

- Title: Attached-Vertex Vetoes, Core-Degree Bottlenecks, and Exact ILP Optimality in Multi-Bridge Coalition Games
- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- Predecessor paper (concept DOI): 10.5281/zenodo.24763403
- Predecessor paper version: 10.5281/zenodo.24984697 (v1.0.2)
- Version: 1.0.1 (see `CHANGELOG.md` for changes since v1.0.0)

## Verification

Run the pure-integer / exact-rational verifier in both standard and optimized modes:

```bash
python3 -I -B verify_attached_veto_ilp.py
python3 -I -B -O verify_attached_veto_ilp.py
```

Expected output:
`THM1_CHECKS=36 THM2_CHECKS=248 THM3_CHECKS=17 NEG_CONTROLS=2 STATUS=PASS_ALL`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25395704

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25498864
