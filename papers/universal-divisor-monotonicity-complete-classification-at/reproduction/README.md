# Universal Divisor Monotonicity, Complete Classification at Positive Block Size Six, and the Exact All-Integer Finiteness Threshold at Seven

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID: 0009-0007-6512-3326
- **Version:** 1.0.1
- **DOI:** `10.5281/zenodo.25500344`
- **Previous version:** `https://doi.org/10.5281/zenodo.25409330`

## Changes from Version 1.0.0

Following post-release review, Version 1.0.1 applies two targeted refinements without altering any theorem statement, classification, or verification script:

1. Corrected the Proportional-Line Collapse identity (7) in Section 3 (Theorem 2, Part (a), Subcase 2b) from $r_1(6, p_2, 3) - r_1^2(1, k^2, 1)$ to $r_1(6, k p_2, 3) - r_1^2(1, k^2, 1)$ and updated the corresponding spanning vector to $(6, k p_2, 3)$.
2. Expanded the proof of Corollary 1 to show the explicit case-by-case finite intersections yielding $|\mathcal{O}_3 \cap \mathcal{O}_4| = 6$ and $|\mathcal{O}_3 \cap \mathcal{O}_5| = 4$.

## Verification

Run the standalone exact rational verifier (unchanged from Version 1.0.0; standard library `fractions` and `sys` only; zero floating-point operations and zero `assert` statements):

```bash
python3 -I -S -B verify_p1eq6_and_all_integer_finiteness.py
python3 -I -S -B -O verify_p1eq6_and_all_integer_finiteness.py
python3 -I -S -B verify_p1eq6_and_all_integer_finiteness.py --negative
```

The first two commands produce byte-identical output ending in `ALL_CHECKS_PASSED` (exit code `0`, empty stderr); the `--negative` control exits with code `2`.

## Build Record

- **PDF:** `p1eq6_and_all_integer_finiteness_1.0.1.pdf` (10 pages, 426425 bytes, `Producer: pdfTeX-1.40.24`, `CreationDate: Mon Dec 21 16:44:03 2026 UTC`)
- **PDF SHA-256:** `d330319920d6c584eaf9b9f2516df0ca4ca0707e2032647f7d807533bb8ab4e9`

## Integrity Check

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25500344
