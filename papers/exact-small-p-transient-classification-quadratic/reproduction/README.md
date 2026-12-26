# Conjectured Exact Small-p Transient Classification and Quadratic Colength Deficit for <x, x-d, x-1, x+1> (certified for d <= 25)

## Author
Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID: `0009-0007-6512-3326`  
https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.3 (Working Manuscript, December 24, 2026)

## Contents
- `paper/main.tex`: LaTeX source for the 5-page US Letter manuscript.
- `paper/main.pdf`: Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq66.py`: Pure-integer standard-library verifier (Python >= 3.9) auditing eight gates across all initial-period instances `q = 0`, `p = 3 + r` (`1 <= r <= d`) for `d in {2, ..., 25}` (324 instances).
- `CHANGELOG.md`: Revision history.
- `SHA256SUMS`: SHA-256 checksums for all files in this package.

## Verification
Requires Python >= 3.9 (standard library only, `sys`). Run the verifier in standard mode, optimized mode, and negative-control mode:

```bash
python3 -I -B verification/verify_self_w2_p01_oq66.py
python3 -I -B -O verification/verify_self_w2_p01_oq66.py
python3 -I -B verification/verify_self_w2_p01_oq66.py --negative
```

Expected results:
- Standard and optimized modes exit `0` with identical stdout (`8/8 PASS`).
- Negative-control mode (`--negative`) exits `1` (`0/8 PASS`).

## Revision Notes
- **Version 1.0.3 (post-release review, December 24, 2026):** Retitled manuscript to mark the classification as conjectured for all `d` and certified for `d <= 25`; qualified Abstract, At a Glance, Corollary 4, and Table 2 Gate 8 so `mu <= 9` / `mu <= 6` are explicitly conditional on the `q >= 1` formulas of `Jung2026b`; added the `(S : K_S)` equivalence remark (`0 in K_S`), clarified Conjecture 3(3) alternation holds only up to `d/2`, marked Remark 5 conditional on Conjecture 3, and tightened Open Question 2 wording. Verifier file unchanged.
- **Version 1.0.2 (post-release review, December 23, 2026):** Fixed the domain bound in Conjecture 3(3) from `r <= d/2` to `r <= min(d/2, d - 6)` so `d = 10, r = 5` is not wrongly assigned `mu = 8`. Corrected right-tail phrasing in the Abstract, At a Glance, paragraph after Conjecture 1, and Section 3 to state that the deficit depends on `s = d - r` and the parity of `d` (coinciding across both parities only for odd `s >= 7`). Added the explicit `(S : K_S) = {s in S : s + K_S subseteq S}` definition, cited `Jung2026a` in Section 1, clarified `d = 4, r = 4` for `mu_asym` and `d <= 8` in Conjecture 3(1), replaced `int.bit_count()` with `bin(...).count("1")` for Python 3.9+ compatibility, and updated `README.md` (`SHA256SUMS`, 5-page count, Python >= 3.9).
- **Version 1.0.1 (post-release review, December 22, 2026):** Relabeled the unproved all-`d` closed-form statements (former Theorems 1 and 3) as Conjectures 1 and 3, verified exhaustively for `2 <= d <= 25` (`q = 0`, 324 instances) with no analytic proof claimed for `d > 25`. Scoped Corollary 2 as conditional on Conjecture 1 and retitled Corollary 4 for `d <= 25`.

## AI Tools Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## Identifiers
- Concept DOI: https://doi.org/10.5281/zenodo.25467807
- Prior published version (1.0.1): https://doi.org/10.5281/zenodo.25512497

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25553581

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25603983
