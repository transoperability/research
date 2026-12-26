# Tree fan-out and check spacing for reliable multicast under independent and common-shock losses

Version 1.0.3 (Previous version: `doi:10.5281/zenodo.25551952`; prior v1.0.1: `doi:10.5281/zenodo.25544949`; concept: `doi:10.5281/zenodo.25523843`)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)

## Reproduction

Verify checksums and run the read-only standard-library verifier:

```bash
sha256sum -c SHA256SUMS
python3 -I verification/verify_multicast_tree.py
python3 -I -O verification/verify_multicast_tree.py
python3 -I verification/verify_multicast_tree.py --negative-check
python3 -I verification/verify_five_share_exclusion.py
python3 -I -O verification/verify_five_share_exclusion.py
python3 -I verification/verify_five_share_exclusion.py --negative-check
```

Expected normal output ends with `MULTICAST_TREE_PASS`. The negative control (`--negative-check`) asserts that `(3, 6)` remains optimal at `rho = 1/2` and exits with code `1`.

## Files

- `paper.pdf` — compiled manuscript (Version 1.0.3)
- `paper.tex` — LaTeX source
- `verification/verify_multicast_tree.py` — read-only exact rational verifier (Python stdlib only, updated in 1.0.3 with unclipped window and strict `s=1/20` uniqueness checks)
- `verification/verify_five_share_exclusion.py` — exact five-share proof and positive-share witness
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612976
