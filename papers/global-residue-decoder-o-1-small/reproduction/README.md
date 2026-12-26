# Global Residue Decoder, Small-d Three-Column Localization, and Complete Closure for <x, g1, g2, x+1>

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
**Version:** 1.0.1 (Working Manuscript, December 22, 2026)

## Contents
- `paper/main.tex`: LaTeX source (US Letter)
- `paper/main.pdf`: Compiled manuscript PDF
- `verification/verify_self_w2_p01_oq56.py`: Pure-integer standard-library verifier (imports only `sys`; zero floating-point operations, zero divisions, zero modulo operators, zero assert statements)
- `SHA256SUMS.txt`: SHA-256 checksums for all files in this package

## Verification
Run the verifier in normal and optimized Python modes:
- `python3 -I -B verification/verify_self_w2_p01_oq56.py`
- `python3 -I -B -O verification/verify_self_w2_p01_oq56.py`
- `python3 -I -B verification/verify_self_w2_p01_oq56.py --negative` (expected exit code 1)

Expected result: `SUMMARY: 8/8 PASS` (exit `0`) in both normal and `-O` modes; exit `1` under `--negative`.

## Revision Notes
- **Version 1.0.1 (post-release review, December 22, 2026):** Separated the three-column small-d localization out of Theorem 2 into Conjecture 1 (verified computationally for `6 <= p <= 20`, `2 <= d < p - 3`; no analytic proof claimed). Kept Theorem 2 strictly for the proved O(p) Frobenius formula and moved the balance argument into a clearly labeled heuristic motivation paragraph. Updated title, PDF metadata, Abstract, At-a-Glance, Table 1 caption, Verification Summary, and Open Question 1 accordingly. Removed standalone abbreviation from keywords.

## AI Tools Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25512475
