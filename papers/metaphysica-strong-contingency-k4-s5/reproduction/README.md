# Strong contingency on small transitive and Euclidean frames

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- inputs/REPORT.md — supporting notes with corrected enumeration totals. The proposed strong-completeness arguments remain conjectural, as explained in the appendix.
- `inputs/TARGET_NOTE.md`
- `verification/verify_strong_contingency_20261202.py`
- `verification/verify_minimality_and_eucl_20261213.py`
- `verification/verify_n5_s5_and_bimodal_20261214.py`
- `witnesses/strong_contingency_witnesses_20261202.json`

## Replay

Run from this folder:

```bash
sha256sum -c SHA256SUMS && \
python3 -I -B -O verification/verify_strong_contingency_20261202.py && \
python3 -I -B -O verification/verify_minimality_and_eucl_20261213.py && \
python3 -I -B -O verification/verify_n5_s5_and_bimodal_20261214.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25235354
