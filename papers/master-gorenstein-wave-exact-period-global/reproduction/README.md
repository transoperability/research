# The Master Gorenstein Wave: Exact Period P = mw + 1, Global Palindrome Symmetry, and Complete Block Law

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
**Version:** 1.0.0 (Working Manuscript, December 20, 2026)

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF manuscript.
- `verification/verify_self_w2_p01_oq85.py` — Standalone pure-integer verifier (imports only `sys`; zero floating-point operations, zero division or modulo operators, zero `assert` statements; strictly linear indexing `p_j = p_0 + j` and canonical trace ideal `tr(K(S_j))`).
- `SHA256SUMS.txt` — SHA-256 checksums for all files in this package.

## Verification

Run from `verification/`:

```bash
python3 -I -B verify_self_w2_p01_oq85.py
python3 -I -B -O verify_self_w2_p01_oq85.py
python3 -I -B verify_self_w2_p01_oq85.py --negative
```

Expected output:

- Normal runs (`-I -B` and `-I -B -O`): byte-identical, exit code `0`, `TOTAL_PASS: 270/270`, `RESULT: PASS`.
  - `GATE1_PERIOD_GORENSTEIN`: 12/12
  - `GATE2_GLOBAL_PALINDROME`: 12/12
  - `GATE3_BLOCK_FORMULAS`: 234/234
  - `GATE4_GLOBAL_PEAK_REM`: 12/12
- Negative control (`--negative`): exit code `1`, `TOTAL_PASS: 0/270`, `RESULT: FAIL`.

## AI Tools Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469129
