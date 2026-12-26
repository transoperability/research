# Exact Finiteness Threshold at Positive Block Size Seven: Complete Classification of Three-Block Open Realizability and Universal Prime Finiteness

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID: 0009-0007-6512-3326
- **Version:** 1.0.2
- **DOI:** `10.5281/zenodo.25543241`
- **Previous version:** `https://doi.org/10.5281/zenodo.25498974`

## Changes from Version 1.0.1

Following post-release review, Version 1.0.2 applies one domain correction and four targeted refinements without changing any theorem statement or classification:

1. Restricted the parity-congruence summary in Section 3 for (p_1, 2, 2) to p_1 >= 3, noting explicitly that at p_1 = 2 every signature (2, p_2, p_3) is obstructed because all balanced orbits lie on r_1 = 1 with C = L/2 (so L - 2C = 0 in (4) and the rank is at most 2).
2. Qualified the opening sentences of the Abstract to prime positive block sizes (matching Theorem 5.1 and Open Question 2), specified odd primes p_1 for equation (3), and tightened the Section 1 half-level heuristic wording.
3. Updated the Vandermonde and Boundary-Interior test triples in `CHECK_2_ALGEBRAIC_CRITERIA` of `verify_p1eq7_finiteness_classification.py` to balanced triples with explicit balance checks.

## Exact Rational Verification

Run the standalone pure-`Fraction` verifier (stdlib `fractions` and `sys` only; zero floats, zero `float()` calls, zero `assert` statements):

```bash
python3 -I -S -B verify_p1eq7_finiteness_classification.py
python3 -I -S -B -O verify_p1eq7_finiteness_classification.py
python3 -I -S -B verify_p1eq7_finiteness_classification.py --negative
```

The first two commands produce byte-identical output ending in `ALL_CHECKS_PASSED` (exit code `0`, empty stderr); the `--negative` control exits with status `2`.

## Build Record

- **PDF:** `p1eq7_finiteness_classification_1.0.2.pdf` (10 pages, 311171 bytes, `Producer: pdfTeX-1.40.24`, `CreationDate: Tue Dec 22 11:02:47 2026 UTC`)
- **PDF SHA-256:** `5795576829916b4666dbc1b278bf7cd166f683dd92d826161ac7a8dbc0417e49`

## Integrity Check

```bash
sha256sum -c SHA256SUMS.txt
```

Previous version: https://doi.org/10.5281/zenodo.25498974

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543241

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543241
