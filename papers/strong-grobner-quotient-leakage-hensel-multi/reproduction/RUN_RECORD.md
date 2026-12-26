# Run Record

- **Date:** 2026-12-16
- **Python:** `/usr/bin/python3` (Python 3.11.2), dual-mode `-I -B` vs `-I -B -O` (`0`-byte diff)
- **AST Gate:** `asserts=0, floats=0, divs=0, eval_exec_float=0`
- **LaTeX:** 3-pass `pdflatex` (`main.pdf`, 3 pages, US Letter `612 x 792 pts`, 0 warnings, 0 overfulls)
- **Verification:** Scaled triangle $T_a$ ($6$ cases), Hensel prime-power & CRT ($11$ cases), non-grid $\Omega_4$ SNF ($6$ moduli including brute-force for $n \le 12$).

## 1.0.2 (2026-12-21)
- Released as 1.0.2: version 1.0.1 was already published (10.5281/zenodo.25480336); this is candidate 1.0.1-rc2 under the next version number.
- Applied post-release review corrections for `10.5281/zenodo.25290487` (Theorem 3 credited to Smith 1861 Art. 17–18 and Butson & Stewart 1955; dropped unnecessary `d_i != 0` condition via `gcd(0,n)=n`).
- Clarified `d=2` in Table 1 row `Thm 2 (p^e)`.
- Recompiled `paper/main.pdf` via `pdflatex` (2 passes, 3 pages, Letter, zero warnings/errors).
- Visually inspected all 3 rendered PNG pages (150 dpi): clean layout, no clipping/overlap.
- Re-ran `/usr/bin/python3 -I -B evidence/verify.py` and `-O`: both `rc=0`, byte-identical stdout (stdout-only; removed disk write).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25552628
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
