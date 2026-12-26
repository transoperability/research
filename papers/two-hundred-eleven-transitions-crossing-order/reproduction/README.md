# Two Hundred Eleven Transitions: Crossing Order 5000, Reset Width 33, Pre-Jump Width 165, and Sixth Period-145 Macro-Block

**Author:** Henry Chan Jung (`0009-0007-6512-3326`), B2AGI · TRANSOPERABILITY  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1  
**Date:** 2026-12-25  
**License:** CC-BY-4.0

## Contents

- `main.pdf` — Typeset manuscript (3 pages, A4)
- `main.tex` — LaTeX source
- `fig1_h168.png` — Reset and pre-jump interval dynamics figure (`150 <= o <= 211`, ending at `m = 5020`)
- `verify_h168.py` — Pure standard-library exact rational verifier (dual-mode compatible, zero floating-point arithmetic, zero `assert` statements)
- `CITATION.cff` — Citation metadata (`CC-BY-4.0`)
- `CHANGELOG.md` — Revision history
- `SHA256SUMS` — SHA-256 checksums for package files

## Verification

Full unsplit execution of Checks 1–2 across all 211 pairs takes roughly 7–15 minutes single-core. Split-range, fast tail-only, and tamper-detection flags are provided:

```bash
python3 -I -S -B verify_h168.py --tail-only
python3 -I -B -O verify_h168.py --tail-only
python3 -I -S -B verify_h168.py --negative-test
python3 -I -S -B verify_h168.py --part 1
python3 -I -S -B verify_h168.py --part 2
```

In v1.0.1, `TRANSITIONS` and the `alt_diff_sign` kernel are unchanged from v1.0.0; `--tail-only` (`3/3 checks PASSED`) and `--negative-test` (`tail_sum=4890 offset_bad=1 ok_tail=False`, exit `2`) were verified in both `-I -S -B` and `-I -B -O`. Full Checks 1–2 were not re-executed in this delta update.

## Scope

Check 1 certifies outer positive brackets (`c_min - 1`, `c_max + 1`) and three interior nonpositive probe points (`c_min`, `c_max`, midpoint) at each recorded candidate jump pair `(m_o - 1, m_o)` for `1 <= o <= 211`. Check 2 certifies next-gap clearance at `k + 1` at three sampled points (`max(k + 3, c_min)`, midpoint, `c_max`) and exhaustively checks the start boundary `m = 6`. Full interior contiguity, maximality of `k`, and intermediate non-jump orders are not exhaustively scanned by `verify_h168.py` and are separated as Conjecture 4.

Concept DOI: https://doi.org/10.5281/zenodo.25518572  
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25518573

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25634109
