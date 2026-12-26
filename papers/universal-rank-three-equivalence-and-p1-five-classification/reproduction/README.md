# Universal Rank-Three Equivalence for Three-Block Open Realizability and Complete Classification at Positive Block Size Five

Version: 1.0.2 (Previous version: https://doi.org/10.5281/zenodo.25497897)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `universal-rank-three-equivalence-and-p1-five-classification_1.0.2.pdf`: Compiled manuscript (A4, pdfTeX, 7 pages).
- `universal-rank-three-equivalence-and-p1-five-classification.tex`: Complete LaTeX source.
- `verify_rank3_p1eq5_classification.py`: Pure standard-library exact rational and Q(sqrt(2)) verification script (unchanged from Version 1.0.1).
- `RUN_RECORD.txt`: Exact build provenance and dual-mode verification transcript.
- `SHA256SUMS.txt`: SHA-256 checksums for all package files.
- `CITATION.cff`: Citation metadata.
- `LICENSE`: CC-BY-4.0 license text.

## Changes from Version 1.0.1

Following post-release review, Version 1.0.2 applies two mathematical corrections and two expository clarifications (leaving Theorems 1-3, the four rho values in Corollary 1, and the verification script otherwise unchanged):

1. Corrected the printed rank-3 balanced triples in the Corollary 1 table for Regime 2 at (5, 10, 2) to (1, 4, 0), (2, 3, 1), (2, 8, 0) and for Regime 4 at (5, 3, 2) to (2, 0, 2), (2, 1, 1), (2, 2, 0), matching the verifier witnesses and the printed exact irrational ratios rho.
2. Aligned the Abstract, Introduction, Theorem 2(a), and Open Question 1 with what the proof of Theorem 2(a) establishes for q >= 7: the counting argument no longer forces rank <= 2 because (q - 1)/2 >= 3, while finiteness of the obstruction list at p_1 = 7 remains open.
3. Clarified the scaling-ratio convention alpha_3 / alpha_2 = u / v in the Abstract to match Theorem 1(a), and noted in Section 5 that the 17 obstructed pairs checked exhaustively by the verifier are sampled from O_5 (whose full infinite family is covered by Theorem 2).

## Verification

Run the verifier in isolated dual-mode and negative-control mode:

```bash
python3 -I -S -B verify_rank3_p1eq5_classification.py
python3 -I -S -B -O verify_rank3_p1eq5_classification.py
python3 -I -S -B verify_rank3_p1eq5_classification.py --negative
sha256sum -c SHA256SUMS.txt
```

Previous version: https://doi.org/10.5281/zenodo.25497897

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543229

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543229
