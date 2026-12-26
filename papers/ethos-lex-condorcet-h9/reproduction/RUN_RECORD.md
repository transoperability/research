# Run record - version 1.0.3

| Command | Last line |
| --- | --- |
| `python3 -I -B verification/verify_condorcet_h9.py` | `ALL CONDORCET H9 VERIFICATION CHECKS PASS (0 FAIL)` |
| `python3 -I -B verification/verify_projection_census_h9.py` | `ALL PROJECTION AND FIVE-ALTERNATIVE CENSUS CHECKS PASS (0 FAIL)` |
| `./pilot_scale_h9` (built from `verification/pilot_scale_h9.c`) | `ALL-4-SUBSETS >= 8: total=15720 -> sz5<=15: 0, sz5>=16: 15720` |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25643358
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
