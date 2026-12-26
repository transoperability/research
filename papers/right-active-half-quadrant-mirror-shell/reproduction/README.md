# The Right-Active Half-Quadrant Mirror-Shell Law: Certified Decoupling on a Finite Grid (Version 1.0.3)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
**Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
**Date:** December 23, 2026
**Previous public version (1.0.2):** `doi:10.5281/zenodo.25553789`

## Revision Notes (1.0.2 -> 1.0.3)

Following post-release technical review:
- **Title scope tightening (CRITICAL fix):** Updated title to *"Certified Decoupling on a Finite Grid with w_L >= 0, w_R >= 1 and Collapse at w_R = 0, m = 2p_L"* so it matches the certified finite grid (`12` generator pairs, `p_L in {6,7,8}`, `m in {2p_L, 2p_L+1, 2p_L+2}`) rather than the entire half-quadrant.
- **Corollary 1 scope:** Separated the general algebraic identity `C = 2` at `w_L = 0` from the certified grid shell structure and explicitly marked the general extension as conjectured.
- **Remark 1 examples gated (Gate 6):** Added `G6_remark1_conductor_examples` to `verification/verify_right_active.py`, directly certifying `S = <42,49,50>` (`F=503`, `PF=[503]`, `|tr(K)\I|=0`, `|G_I|=0`, `|S\D|=252`) and `S = <27,31,32>` (`F=227`, `PF=[161,227]`, `|tr(K)\I|=0`, `|G_I|=0`, `|S\D|=111`).
- **Lineage & metadata:** Added `[RG2009]` and updated `[HHS16]` journal DOI; removed non-domain keywords and internal tags; added `MSC 2020: 20M14, 13H10, 13D02`; renamed top-level directory, figure, and script to clean public names; updated header to `December 23, 2026 · Version 1.0.3`.

## Contents

- `paper/main.tex` — LaTeX source (`10pt,a4paper`).
- `paper/main.pdf` — Compiled A4 manuscript (sole PDF in package).
- `paper/fig_right_active.png` — Two-panel figure (phase map + active vs. collapsed profiles).
- `verification/verify_right_active.py` — Pure-integer, division-free, modulo-free, float-free verifier (`sys` only).
- `SHA256SUMS` — SHA-256 digests of all package files.

## Reproduction

```bash
python3 -I -S -B -W error verification/verify_right_active.py
python3 -I -S -B -O -W error verification/verify_right_active.py
# Expected: TOTAL: 410/410 (STATUS: PASS, exit code 0)

python3 -I -S -B -W error verification/verify_right_active.py --negative
# Expected: TOTAL: 0/410 (NEGATIVE_CONTROL: REJECTED_AS_EXPECTED, exit code 1)
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25604683
