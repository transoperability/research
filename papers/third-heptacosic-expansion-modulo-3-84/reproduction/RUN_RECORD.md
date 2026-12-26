# Run Record

- **Date (UTC):** 2026-12-25
- **Version:** 1.0.1
- **Moduli:** `MOD_Y = 3^84 = 11972515182562019788602740026717047105681`, `MOD_D = 3^81 = 443426488243037769948249630619149892803`
- **Verifier:** `verification/verify_mod11972515182562019788602740026717047105681_heptacosic.py`
- **Modes:** `python3 -I -B` and `python3 -I -B -O` (read-only, stdlib only)
- **Result:** `passed=112 failed=0` (0 B diff, 0 B stderr, stdout SHA-256 `a38f27510af19ab0a75baa82babe0200937c08b7874404fb263afb2b622cfb98`)
- **Negative / Mutation Checks:** `--mutate 1`, `--mutate 2`, `--mutate 3`, `--negative` all exit `1`; invalid args (`--bogus`) exit `2`.
- **Figure:** `paper/generate_fig.py` -> `paper/fig1_heptacosic_3p84.pdf`
- **Typesetting:** 3-pass `pdflatex` -> `paper/main.pdf` (5 pages, 0 warnings, 0 errors, 0 overfull/underfull)
- **Archive DOI:** https://doi.org/10.5281/zenodo.25539370

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25619930
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
