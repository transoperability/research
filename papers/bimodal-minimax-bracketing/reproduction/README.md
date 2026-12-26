# Value-Certified Bracketing for Bimodal Scalar Local Minimax Problems (v1.0.3)

Extension of [doi:10.5281/zenodo.24974517](https://doi.org/10.5281/zenodo.24974517) (v1.0.1 [doi:10.5281/zenodo.24979331](https://doi.org/10.5281/zenodo.24979331)) relaxing the single-maximizer assumption to bimodal inner payoffs with competing local maxima.

Concept DOI: [doi:10.5281/zenodo.25289155](https://doi.org/10.5281/zenodo.25289155)
Previous version (v1.0.1): [doi:10.5281/zenodo.25615122](https://doi.org/10.5281/zenodo.25615122)

See `CHANGELOG.md` for details of the v1.0.3 revisions.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_bimodal_minimax.py
python3 -I -B -O verification/verify_bimodal_minimax.py
```

Note: `verification/verify_bimodal_minimax.py` checks 5 finite bimodal instances (all with `z = 1`) and 2 negative controls; it does not verify the impossibility theorem, limit-point classification, or query bound, which are proved in the manuscript.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626210
