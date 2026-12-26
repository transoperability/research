# Shifted Triangular Decay and +12 Reset Whiplash to Width 17

Exact rational certification of the tabulated 61-plateau blow-up defect ratio staircase at the 60 unit-step jump transition pairs `(m_j - 1, m_j)` (`1 <= j <= 60`) and the starting boundary `m = 6` (`121` distinct orders evaluated within `6 <= m <= 1367`). All spacing, record, and biconditional claims beyond the 121 evaluated orders are conditional on the tabulated jump set `J_60` being complete and on full-`c` contiguity with no stray islands; intermediate orders, `c` values outside the sampled probes, and `k >= k* + 2` are not certified by `verify_h152.py`.

Version `1.0.2` addresses post-release review items; see `CHANGELOG.md`.

- **Concept DOI:** `10.5281/zenodo.24763403`
- **Previous version (v1.0.1):** `doi:10.5281/zenodo.25548945`
- **Prior version (v1.0.0):** `doi:10.5281/zenodo.25487245`

## Author
- Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com/ · https://www.transoperability.org/, ORCID `0009-0007-6512-3326`)

## Key Results (Tabulated Brackets)
- **Five transition pairs beyond `m = 1246`:**
  - `o = 56` (`m = 1270`, `D_55 = 24`): pre `(1269, 2583)` window `[2802, 2883]` (`L_pre = 82`), reset `(1270, 2586)` window `[2838, 2851]` (`L_res = 14`, step `-1`).
  - `o = 57` (`m = 1294`, `D_56 = 24`): pre `(1293, 2632)` window `[2855, 2937]` (`L_pre = 83`), reset `(1294, 2635)` window `[2893, 2904]` (`L_res = 12`, step `-2`).
  - `o = 58` (`m = 1318`, `D_57 = 24`): pre `(1317, 2681)` window `[2909, 2991]` (`L_pre = 83`), reset `(1318, 2684)` window `[2948, 2956]` (`L_res = 9`, step `-3`).
  - `o = 59` (`m = 1342`, `D_58 = 24`): pre `(1341, 2730)` window `[2962, 3045]` (`L_pre = 84`, crossing `c = 3000`), reset `(1342, 2733)` window `[3004, 3008]` (`L_res = 5`, step `-4`). Ties the elevated trough `5`, matching a septuple 121-gap pattern (`73 -> 97^3 -> 121^7`).
  - `o = 60` (`m = 1367`, `D_59 = 25`): pre `(1366, 2781)` window `[3017, 3102]` (`L_pre = 86`), reset `(1367, 2784)` window `[3054, 3070]` (`L_res = 17`, step `+12`). Series-table record whiplash `+12` (breaking `Delta L_res(44) = +11`, attained on arrival at `o = 45`) and largest tabulated reset width `17`, with both the pre-jump window `[3017, 3102]` and the reset window `[3054, 3070]` lying entirely above `c = 3000`.
- **Tabulated block spacing:** `73 -> 97^3 -> 121^7` linking `m_24 = 495, m_29 = 616, m_34 = 737, m_39 = 858, m_44 = 979, m_49 = 1100, m_54 = 1221, m_59 = 1342`.
- **Tabulated tail (`9 <= o <= 59`, `131 <= m <= 1366`, `1236` orders, `51` spacings):** thirty-nine `24`s and twelve `25`s, exact reduced mean spacing `412/17`, ratio `17/412`, effective tail ratio `841/412` (`29^2/412`), and `51/51` sign biconditional `D_o = 25 <=> Delta L_res(o) > 0` on the tabulated pairs.

## Exact Reproduction
Run `verify_h152.py` in isolated standard-library Python 3 (no external packages, no floating-point arithmetic, no `assert` statements):

```bash
python3 -I -S -B verify_h152.py
python3 -I -B -O verify_h152.py
```

Both invocations produce byte-identical output ending with `SUMMARY: 5/5 checks PASSED`.

To verify tamper sensitivity (perturbs `o = 60` reset upper endpoint `3070 -> 3071` and exits `1`):

```bash
python3 -I -S -B verify_h152.py --negative
```

To verify package checksums:

```bash
shasum -a 256 -c SHA256SUMS
```

## Package Contents
- `main.pdf` — typeset A4 manuscript
- `main.tex` — LaTeX source
- `fig1_h152.png` — 300 DPI summary figure
- `verify_h152.py` — standalone exact rational verifier (with `--negative` tamper control)
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — version history
- `README.md` — this file
- `SHA256SUMS` — SHA-256 digests of package files

Paper and reproduction archive placeholder DOI (pending release): `https://doi.org/10.5281/zenodo.25580906`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25580906
