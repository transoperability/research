# Correctness Certificates for Weighted Bilinear Aggregation

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `verification/WeightedAggregation.lean`
- `verification/check_weighted_aggregation.py`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/WeightedAggregation.lean`
- `python3 -I -B -O verification/check_weighted_aggregation.py`
