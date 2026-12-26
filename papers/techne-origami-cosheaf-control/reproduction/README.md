# Facet planarity in folded and flat Miura-ori and Rosette origami

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/  
Prior Zenodo release (v1.0.2): https://doi.org/10.5281/zenodo.24976277

- `paper/main.pdf` — the paper (`1.0.3`).
- `certificates/origami_cosheaf_polymatroid_proof.md`
- `certificates/origami_cosheaf_polymatroid_proof_v2.md`
- `verification/verify_origami_cosheaf_v1.py`
- `verification/verify_origami_cosheaf_v2.py`
- `verification/verify_origami_cosheaf_v3.py`
- `verification/verify_weighted_matroid_counterexample.py`
- `witnesses/origami_witnesses.json`
- `witnesses/origami_witnesses_v2.json`

## Replay

Run from this folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_origami_cosheaf_v3.py
python3 -I -B verification/verify_weighted_matroid_counterexample.py
python3 -I -B -O verification/verify_weighted_matroid_counterexample.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421718
