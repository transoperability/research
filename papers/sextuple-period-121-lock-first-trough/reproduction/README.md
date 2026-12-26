# Sextuple Period-121 Lock-In via the First Trough Above 4

Exact rational certification of the 55 jump-order transition pairs (`m_j - 1`, `m_j`) and starting boundary `(6, 2)` (`111` orders total) of the blow-up defect ratio sequence up to `m_55 = 1246`. Version `1.0.1` (see `CHANGELOG.md`).

## Author
- Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)

## Key Results
- **Three new exact transitions beyond `m = 1173`:**
  - `o = 53` (`m = 1197`, `D_52 = 24`): pre `(1196, 2434)` window `[2639, 2718]` (`L_pre = 80`), reset `(1197, 2437)` window `[2677, 2685]` (`L_res = 9`, step `-2`).
  - `o = 54` (`m = 1221`, `D_53 = 24`): pre `(1220, 2483)` window `[2693, 2772]` (`L_pre = 80`), reset `(1221, 2486)` window `[2733, 2737]` (`L_res = 5`, step `-4`). First trough strictly above `4`, locking sextuple period-121 (`73 -> 97^3 -> 121^6`).
  - `o = 55` (`m = 1246`, `D_54 = 25`): pre `(1245, 2534)` window `[2748, 2829]` (`L_pre = 82`, crossing `c = 2800`), reset `(1246, 2537)` window `[2784, 2798]` (`L_res = 15`, step `+10`, new all-time maximum reset width `15`).
- **Block staircase:** `73 -> 97^3 -> 121^6` locking `m_24 = 495, m_29 = 616, m_34 = 737, m_39 = 858, m_44 = 979, m_49 = 1100, m_54 = 1221`.
- **Saturated tail (`9 <= o <= 54`, `1115` orders, `46` plateaus):** thirty-five `24`s and eleven `25`s, exact mean duration `1115/46`, jump density `46/1115`, effective slope `2276/1115`, and observed `46/46` sign biconditional `D_o = 25 <=> Delta L_res(o) > 0`.
- **Intermediate orders:** Extending `k*(m) = 2m - 10 + o(m)` with non-decreasing `o(m)` across all `6 <= m <= 1246` is stated as Conjecture 1.

## Exact Reproduction
Run `verify_h151.py` in isolated standard-library Python 3 (no external packages, no floating-point arithmetic, no `assert` statements):

```bash
python3 -I -S -B verify_h151.py
python3 -I -B -O verify_h151.py
```

Both invocations produce byte-identical output ending with `SUMMARY: 5/5 checks PASSED`.

## Package Contents
- `main.pdf` — typeset 3-page A4 manuscript
- `main.tex` — LaTeX source
- `fig1_h151.png` — 300 DPI summary figure
- `verify_h151.py` — standalone exact rational verifier (unchanged from v1.0.0)
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — changes since v1.0.0
- `README.md` — this file
- `SHA256SUMS` — SHA-256 digests of package files

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25479050

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25500206
