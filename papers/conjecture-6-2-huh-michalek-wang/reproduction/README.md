# Conjecture 6.2 of Huh–Michałek–Wang–Xiao Holds for All Matroids of Rank at Most Three (1.0.2)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Status: Revision 1.0.2 (Concept DOI: 10.5281/zenodo.25550407; previous version 1.0.0: 10.5281/zenodo.25550408)

## Summary
The numerical rank-at-most-three case of Conjecture 6.2 of Huh, Michałek, Wang, and Xiao (`arXiv:2610.34562v1`) follows from Wagner's basis-Rayleigh theorem (`arXiv:math/0403216`) together with the classical cases. This package accompanies the proof of the strictly stronger coefficient-wise basis-polynomial form for every matroid of rank `1 <= d <= 3`, together with the exact equality characterization (`si(M) ≅ U_{3,3}`) for the 3-partition. The general rank `d >= 4` conjecture remains open.

## Reproduction
Both verifiers are independent implementations of the same single-element extension generation scheme (with color-refinement canonical form; agreement with the Mayhew–Royle census is an external oracle check).
1. Pure Python standard-library verifier (zero floats, zero division, zero asserts):
   - Checks all 107 matroids for `K <= 8` on every degree-6 monomial with nonzero RHS, plus all 383 matroids at `K = 9` on the unique complementary square-free monomial (`2,442,368` coefficient checks, `0` violations).
   - On the Vámos matroid `V_8`, checks **one basis** `b0 = (0,1,2,4)` across the 5 nonclassical indecomposable cover types (`18,080` monomial coefficient checks, `0` violations).
   ```bash
   python3 -I -B verify_huh_2610_rank3_correlation_6zero.py
   python3 -I -B -O verify_huh_2610_rank3_correlation_6zero.py
   python3 -I -B verify_huh_2610_rank3_correlation_6zero.py --negative
   ```
   Expected normal output matches `py_out.txt` byte-for-byte (`SHA-256: 5241137ea47a7a2cfedd4449fd806b49b1e3c4945a4852d77950c91c91226ea0`).
2. Float-free ISO C99 verifier:
   - Checks all 490 matroids and 32,840 bases directly on every degree-6 monomial with nonzero RHS (`41,649,801` coefficient checks summed over bases, `0` violations; outside `supp f_M^2` the inequality is trivial).
   - On `V_8`, checks all 65 bases at `x = 1` for `r=1,m=4` and one `2+1+1` partition per basis (`r=1,m=3`).
   ```bash
   cc -O3 -std=c99 -Wall -Wextra -Wno-maybe-uninitialized verify_huh_2610_rank3_correlation.c -o verify_c
   ./verify_c
   ./verify_c --negative
   ```
   Expected normal output matches `c_out.txt` byte-for-byte (`SHA-256: 58209b01d62a89dacad2d0327afbd02992672371cd1ce10b96420459e26fcae5`).
3. Lean 4 source: `Huh2610Rank3MatroidCorrelation.lean` (arithmetic fragments only — does not formalize matroids or the enumeration; shipped unmodified and not recompiled in this release).

## Integrity
```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617198
