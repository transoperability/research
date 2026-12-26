# Verification & Build Run Record

- **Release:** `spectral-sweep-cut-certificates` Version `1.0.1`
- **Date (UTC):** `2026-12-23` (`2026-12-24 KST`)
- **Concept DOI:** `10.5281/zenodo.25578928`
- **Previous Public Version (1.0.0):** `10.5281/zenodo.25578929`

## 1. Exact Rational Verification Script

- **Script:** `verify_sweep_cut_certificates.py` (`20,052` bytes)
- **Script SHA-256:** `9aa302ddc2978c4896974987c0a664d681f8671230f09e255c00d4a483e54235`
- **AST check:** `floats=0, float_calls=0, asserts=0`
- **Standard mode:** `python3 -I -S -B -W error verify_sweep_cut_certificates.py` -> Exit code `0` (~12.7s)
- **Optimized mode:** `python3 -O -I -S -B -W error verify_sweep_cut_certificates.py` -> Exit code `0` (0-byte stdout diff vs. standard mode)
- **Negative control:** `python3 -I -S -B -W error verify_sweep_cut_certificates.py --negative` -> Exit code `2` (3/3 corruptions caught: volume, inertia, residual)

### Exact Output Summary

```text
CHECK1_BARRIER_EQUALITY cases=9 status=PASS
CHECK2_CERT n=15 K=12 wmin=10 N_sub=405 B=1/11 lam3_lt_B=True const=8 delta_ok=True ratio=98/75 status=PASS
CHECK2_CERT n=17 K=15 wmin=14 N_sub=561 B=2/29 lam3_lt_B=True const=8 delta_ok=True ratio=854/527 status=PASS
CHECK2_CERT n=21 K=23 wmin=19 N_sub=1029 B=2/41 lam3_lt_B=True const=8 delta_ok=True ratio=589/329 status=PASS
CHECK2_CERT n=31 K=49 wmin=44 N_sub=3131 B=2/89 lam3_lt_B=True const=8 delta_ok=True ratio=788/279 status=PASS
CHECK2_CERT n=51 K=132 wmin=119 N_sub=13617 B=2/239 lam3_lt_B=True const=8 delta_ok=True ratio=3703/795 status=PASS
CHECK3_BAND_COUNTEREXAMPLE b=16 r=2 s=2 D=17 lam=12/17 claimed=15/17 candidate=11/17 status=PASS
STATUS=PASS_ALL
TOTAL_FNV1A_64=96ed22bde35b7ed5
```

## 2. LaTeX Compilation & PDF Output

- **Compiler:** `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 consecutive passes)
- **Warnings / Overfull / Underfull boxes:** `0`
- **Output:** `main.pdf` (`8` pages, `351,490` bytes)
- **`main.pdf` SHA-256:** `2ca8ac62b743f6843d3d95d83df41238ba8848b2accb67d355ef2cffaef6bcd4`
- **`main.tex`:** `32,341` bytes, SHA-256 `113fc34321ed445aa8a06cac745af9127c15bebf1d00934f8a4ebb922feea03b`
- **Visual inspection:** Key rendered pages (`140 DPI` via `pdftoppm`) inspected with clean typography, zero clipping, and zero overlap.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25651947
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
