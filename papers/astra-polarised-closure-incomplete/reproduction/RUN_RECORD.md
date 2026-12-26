# Run record — version 1.0.4, 25 December 2026

Fresh build and replay of `astra-polarised-closure-incomplete-1.0.4`.

Environment:
- Python: `3.11.2` (`3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]`)
- NumPy: `2.1.3`
- SymPy: `1.13.3`

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| `python3 -I -B verification/verify_astra_closure_v1.py --time` | PASS | 95.69 s | `ASTRA_POLARISED_CLOSURE_PASS gauge_n6e12=49 k33=26 c4=4 slices=49/26/13 ring_unif=4/6 ring_twist=6/6 trees=384 best_kappa=7.57e+03 maxsnr_kappa=4.34e+04 worst_kappa=9.40e+07 fisher_rel_diff=2.62e-09 elapsed=95.69s` |
| `python3 -I -B verification/verify_astra_closure_v2.py --time` | PASS | 78.90 s | `ASTRA_POLARISED_CLOSURE_V2_PASS c3_split=(22/2,22/2) ring_abs_err=2.67e-15 parity_err=4.74e-16 unif_null=1.18e-11 min_sv_margin=4.48e-06 proj_diff=6.98e-08 elapsed=78.90s` |
| `pdflatex main.tex` (3-pass) | PASS |  | 0 errors, 0 undefined refs, 0 Overfull hbox, 14 pages |

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25622687
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
