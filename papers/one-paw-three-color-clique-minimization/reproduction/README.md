# The paw graph decides clique minimization for every three-color binary model (v1.0.1)

- **Author:** Henry Chan Jung (Independent Researcher, Seoul, Republic of Korea · B2AGI · TRANSOPERABILITY)
- **Portals:** https://www.transoperability.com/ · https://www.transoperability.org/
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Concept DOI:** https://doi.org/10.5281/zenodo.25071301
- **Published Baseline (v1.0.0):** https://doi.org/10.5281/zenodo.25071302

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify.py
python3 -I -B verification/verify_isomorphism_and_hstar.py
```

Both verification scripts produce byte-for-byte identical output under `python3 -I -B` and `python3 -I -B -O`. `verification/verify.py` is preserved byte-for-byte from v1.0.0. No Lean 4 formal proof files are included in this release.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25180254
