# Verification & Build Run Record

- **Release:** `n7_lpsd_rational_bounds` Version `1.0.1`
- **Date (UTC):** `2026-12-23` (`2026-12-24 KST`)
- **Concept DOI:** `10.5281/zenodo.25578798`
- **Previous Public Version (1.0.0):** `10.5281/zenodo.25578799`

## 1. Exact Rational Verification Script

- **Script:** `scripts/verify_n7_lpsd_bounds.py` (`11,278` bytes)
- **Script SHA-256:** `86fec96c597d4a7e6ef7cb3a87aa052d55d9ddd6c3722276404fbe385a68f4a7`
- **Standard mode:** `python3 -I -S -B -W error scripts/verify_n7_lpsd_bounds.py` -> Exit code `0`
- **Optimized mode:** `python3 -O -I -S -B -W error scripts/verify_n7_lpsd_bounds.py` -> Exit code `0` (0-byte stdout diff vs. standard mode)
- **Negative control:** `python3 -I -S -B -W error scripts/verify_n7_lpsd_bounds.py --negative` -> Exit code `2` (4/4 corruptions caught across Checks 1–4)

### Exact Output Summary

```text
CHECK1_722: PASS | alpha=133/250 t=-117/133 beats_reg_7gon=True min_det=17378842971057/138630873846125000
CHECK2_732: PASS | alpha=37/50 t=-13/37 triples=35/35 beats_reg_7gon=True min_det=277942933/310858830000
CHECK3_723_CUBE: PASS | alpha=2/3 t=-1/2 tight=18/21 strict=3/21 rank(P o P)=6
CHECK4_723_DELSARTE_EQ: PASS | c>27/50 alpha_eq>33/50 t_eq>-17/33 f(1)=599/100 f(0)=-207/200 f(27/50)=-63180657/62500000
OVERALL: PASS (4/4 exact rational checks)
```

## 2. LaTeX Compilation & PDF Output

- **Compiler:** `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 consecutive passes)
- **Warnings / Overfull / Underfull boxes:** `0`
- **Output:** `main.pdf` (`9` pages, `383,653` bytes)
- **`main.pdf` SHA-256:** `d406c0909781c0ccf72a6bfd990989b6a313c8ab3f22ccde2df2defdcbbae07e`
- **`main.tex`:** `34,633` bytes, SHA-256 `70b41f69deff2b76e9783d6fc2e430f7fdc95af9c65f9968b8ec78607d345f6d`
- **Visual inspection:** All key rendered pages (`140 DPI` via `pdftoppm`) inspected with clean typography, crisp Figure 1 tick spacing, and zero clipping or overlap.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25651099
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
