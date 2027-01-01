# Shifted Optimistic FTRL Cuts Adaptive Unconstrained Submodular Rounds to Eleven (v1.0.2)

**Author:** Henry Chan Jung — B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · https://www.transoperability.com
**License:** CC-BY-4.0
**Date:** 2027-01-01
**Status:** Revision candidate v1.0.2 following post-release review.

## Release Summary & Checksums

- `usm_shifted_ftrl_v102.pdf`: 135700 bytes, 6 pages, A4 (`595.276 x 841.89 pts`), SHA-256 `f0336b8629d993e21bcccfb80fc944481c2acad099c8ac083fbcc5630279c013`
- `usm_shifted_ftrl_v102.tex`: SHA-256 `692bb8d75a132a4b55084f36d850cf45ecdea2afe4fe8ac03281d8dce6f14cc9`
- `verify_usm_shifted_ftrl.py`: SHA-256 `229d9f319e7c85ccb445ab47ae85e806cc0840f34591f3c3999e876be391bbe2` (unchanged from v1.0.1)
- `CITATION.cff`: SHA-256 `13c8f3a11a8819b6a1358cd60987427f168881223c9800e9703fe8f57f150e19`

## Changes in v1.0.2

- Removed the unsupported claim of full-cone audits on `n = 3, 4, 5, 6` from Remark 1 (Open problem) and from the `Key idea` box (`Limit left:`), leaving the general-`n` `1/8`-cocoercivity question cleanly stated as open.
- Standardized the AI-use disclosure heading to `Use of AI tools.` with the exact required wording as the last unnumbered paragraph before References.
- Bumped `CITATION.cff` to `version: "1.0.2"` and refreshed `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B verify_usm_shifted_ftrl.py
python3 -I -B -O verify_usm_shifted_ftrl.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25868850
