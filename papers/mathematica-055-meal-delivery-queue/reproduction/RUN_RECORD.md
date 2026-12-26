# Run record — version 1.0.3, 25 December 2026

Fresh verification of `mathematica-055-meal-delivery-queue-1.0.3`.

| Step | Result | Output |
| --- | --- | --- |
| `python3 -I -B verification/verify_meal_delivery_batching.py` | PASS (exit 0) | `MEAL_DELIVERY_BATCHING_PASS cap_gain=4/3 save_ord=3 w_peak=1/2 w_off=10 delta_star=1/6 invalid_input=3` |
| `python3 -O -I -B verification/verify_meal_delivery_batching.py` | PASS (exit 0, byte-identical) | same |
| `python3 -I -B verification/verify_meal_delivery_batching.py --bogus` | PASS (exit 2 rejected) | `ERROR: unsupported argument(s): --bogus` |
| `pdflatex -interaction=nonstopmode main.tex` (3-pass, SOURCE_DATE_EPOCH=1798185600) | PASS | 0 errors, 0 warnings, 0 overfulls, 6 pp. |
| `sha256sum -c SHA256SUMS` | PASS | 9/9 OK |

## Version notes

- Addresses the 25 December 2026 review of version 1.0.2: consolidates checksums into a single archive-root `SHA256SUMS` manifest (9/9 OK), adds the weighted/in-tour-delay crossover generalization in Section 4, notes timeout sign invariance in the Abstract, adds a CLI guard to `verify_meal_delivery_batching.py`, and displays Concept DOI `10.5281/zenodo.25021820` on page 1.
- Prior published archive (v1.0.2): https://doi.org/10.5281/zenodo.25622073

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25632845
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
