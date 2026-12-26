# The Second Post-Critical Regime (s >= w + 1): Exact Tripartition into m=2 Descent, m=3 Tent, and m>=4 Law

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
**Version:** 1.0.1 (Working Manuscript, December 22, 2026)

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq84.py` — Standalone pure-integer verifier (imports only `sys`; zero floating-point operations, zero division or modulo operators, zero `assert` statements; strictly linear indexing `p_j = p_0 + j` and canonical trace ideal `tr(K(S_j))`).
- `SHA256SUMS.txt` — SHA-256 checksums for all files in this package.

## Verification

Run from `verification/`:

```bash
python3 -I -B verify_self_w2_p01_oq84.py
python3 -I -B -O verify_self_w2_p01_oq84.py
python3 -I -B verify_self_w2_p01_oq84.py --negative
```

Expected output:

- Normal runs (`-I -B` and `-I -B -O`): byte-identical, exit code `0`, `TOTAL_PASS: 104/104`, `RESULT: PASS`.
  - `GATE1_M4PLUS_REGIME`: 48/48
  - `GATE2_M3_TENT`: 24/24
  - `GATE3_M2_DESCENT`: 20/20
  - `GATE4_SLOPE_REMAINDER`: 12/12
- Negative control (`--negative`): exit code `1`, `TOTAL_PASS: 0/104`, `RESULT: FAIL`.

## Revision Notes

- **Version 1.0.1 (post-release review, December 22, 2026):** Scoped all formal claims in the Abstract, At-a-Glance box, Computational Theorems 1--3, and Computational Corollary 1 to the exact verified grid (`w in {3,5,7,9}`, `m in {2,3,4,5}`; `w in {3,5,7}` for the sequence-slope gate) with general `(w, m)` laws stated explicitly as conjectured patterns without proof. Clarified the `u` domain (`0 <= u <= w-1`, `0 <= u <= w-2` for `m=2`) in the Abstract and Setup. Removed standalone abbreviation from keywords and bumped package version to 1.0.1.

## AI Tools Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25511324
