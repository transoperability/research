# Two Hundred One Transitions: Reset Width 31, Pre-Jump Width 160, and Triple Period-121 Return through Order 4778

**Author:** Henry Chan Jung (`0009-0007-6512-3326`), B2AGI · TRANSOPERABILITY  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1  
**Date:** 2026-12-26  
**Concept DOI:** https://doi.org/10.5281/zenodo.25513850  
**Previous version (v1.0.0):** https://doi.org/10.5281/zenodo.25513851  

## Contents

- `main.pdf` — Typeset manuscript (3 pages, A4)
- `main.tex` — LaTeX source
- `fig1_h167.png` — Window-width and macro-block evolution figure (`o = 1..201`, `6 <= m <= 4778`)
- `verify_h167.py` — Pure standard-library exact rational verifier (dual-mode compatible, zero floating-point arithmetic, zero `assert` statements)
- `CITATION.cff` — Citation metadata (CC-BY-4.0)
- `CHANGELOG.md` — Summary of changes from v1.0.0 to v1.0.1
- `SHA256SUMS` — SHA-256 checksums for package files

## Verification

Quick replay of the 10 newly certified transitions (`o = 192..201`), exhaustive `m = 6` start boundary, and structural Checks 3–5 (~2 min per run):

```bash
python3 -I -S -B verify_h167.py --quick
python3 -I -B -O verify_h167.py --quick
```

Expected result: `SUMMARY: 5/5 checks PASSED`, `ENCLOSURE_STATS: enclosure_128_hits=171, fallback_hits=0, bs_hits=0`, byte-identical stdout across both modes (SHA-256 `61bc32b79e1956a5d46a0937a7572bdf749d294112a77faa8e953d2de0316065`).

Negative control (mutates `o = 200` reset window `cmax_res: 10672 -> 10673`; exits `1`):

```bash
python3 -I -S -B verify_h167.py --negative
```

Full replay over all 201 transitions (expected runtime: tens of minutes depending on CPU):

```bash
python3 -I -S -B verify_h167.py
python3 -I -B -O verify_h167.py
```

Unknown or extra CLI arguments exit `2` with a usage message on stderr.

## Scope

Check 1 certifies outer positive brackets (`c_min - 1`, `c_max + 1`) and interior nonpositive probe points (`c_min`, `c_max`, midpoint) at every jump pair `(m_o - 1, m_o)` for `1 <= o <= 201` (`192 <= o <= 201` in `--quick`). Check 2 certifies next-gap clearance at `k + 1` at left/mid/right of each active window and exhaustively checks the start boundary `m = 6`. Intermediate non-jump orders are not exhaustively scanned by `verify_h167.py` and are stated separately as Conjecture 4 in the manuscript.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25636879
