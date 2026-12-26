# The Mirror-Gap Wave: Exact Residue Intervals, Permanently Empty Shell q = 7, and Ramp-and-Cap Saturation in tr(K(S)) \ C(S) at p_L = 7

Author: Henry Chan Jung
Affiliation: B2AGI · TRANSOPERABILITY
Web: https://www.transoperability.com/ · https://www.transoperability.org/
ORCID: https://orcid.org/0009-0007-6512-3326
Version: 1.0.1
Date: December 21, 2026

## Contents
- `paper/main.pdf` — compiled manuscript (4 pages, US Letter)
- `paper/main.tex` — LaTeX source
- `paper/fig_oq89.png` — 300 DPI PNG figure for the mirror-gap wave (w = 3, 5; m = 6..11)
- `verification/verify_self_w2_p01_oq89.py` — pure-integer dual-mode verifier (imports only `sys`)
- `SHA256SUMS.txt` — SHA-256 checksums for all payload files

## Reproducibility
Run from the package root:
- `python3 -I -B verification/verify_self_w2_p01_oq89.py` (expect `TOTAL_PASS: 120/120`, exit code `0`)
- `python3 -I -B -O verification/verify_self_w2_p01_oq89.py` (byte-identical output, exit code `0`)
- `python3 -I -B verification/verify_self_w2_p01_oq89.py --negative` (expect `TOTAL_PASS: 0/120`, exit code `1`)

## Summary
Decomposes the ideal gap tr(K(S)) \ C(S) at p_L = 7 by Apery shell across (w, m) in {3,5,7,9,11} x {6,7,8,9,10,11}. Certifies the universal constant-20 vector (3,6,6,5) at m = 6, the empty mirror shell q = 7 on the grid, the exact contiguous-interval ramp-and-cap law with shared ceiling 6w+2, and the four-shell traveling wave (2w-3, 2w, 2w, 5).

## Revision Note (Version 1.0.1)

Updated following post-release review: corrected the upper-block endpoint/width mechanism prose to distinguish ramp shells from capped shells; corrected the transition increment computation for m = 6, 7 and scoped it to 6 <= m <= 10; scoped the two-block description in the abstract, Figure 1 caption, and Open Question 1 to the certified grid while adding a Remark documenting the shifted index law beyond the grid (verified at (w,m) = (3,13), where shell q = 14 is empty); replaced the placeholder DOI notice with the assigned DOI; tightened Theorem 3 wording on saturation; and added the verified DOI to Ref. [1].

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25488822
