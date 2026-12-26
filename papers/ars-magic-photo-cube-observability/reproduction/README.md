# Magic Photo Cube Pose Observability (Version 1.0.0)

Companion to Concept DOI `10.5281/zenodo.24750362` (baseline Version 1.0.2: `10.5281/zenodo.24981524`).

## Verification

```bash
sha256sum -c SHA256SUMS
/usr/bin/python3 -I -B -O verification/verify_pose_observability_20261216.py
```

Expected output:
`OBS_CUBE_PASS checks=17 fails=0 poses=24 shapes_se3z=8 half2_distinct=18 max1face=23 pairs2same=208 pairs2diff=640 gallery12=24 masks=24 min_sd=4`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25308899
