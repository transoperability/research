# A strict polynomial comparison for Gomory corner polyhedron edge counts

- **Author**: Henry Chan Jung (`ORCID 0009-0007-6512-3326`, `B2AGI · TRANSOPERABILITY`)
- **Homepages**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: `1.0.4` (Concept DOI `10.5281/zenodo.24774562`, baseline `v1.0.2`: `10.5281/zenodo.24981850`)
- **Keywords**: B2AGI, Transoperability, Theory of Transoperability, ToT

## Replay Instructions
```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/verify_gomory_edges_4n.py
```
Expected Python output:
`VERIFIED_GOMORY_4N checks=11 fails=0 instances2d=10550 positive3d=5 boundary_checks=4 ratio_n10_L100=4permille`

Note: `verification/GomoryCornerEdges4N.lean` (Lean 4.35.0) is preserved byte-for-byte from `v1.0.2` and was checked again with Lean 4.35.0 for this release.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25234152
