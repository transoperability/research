# Run Record

- Package: `halin-evc-nine-sevenths-1.0.0`
- Primary verifier dual-mode execution:
  - `python3 -I -S -B -W error verification/verify_babu_ghosal_simoes_2612_38653.py` -> exit `0`, stderr `0 B`, `SUMMARY passed=60 failed=0 total=60 FNV1A_64=c2ce066992c2ab31`, `VERDICT PASS_ALL`
  - `python3 -I -S -B -W error -O verification/verify_babu_ghosal_simoes_2612_38653.py` -> exit `0`, stderr `0 B`, `DIFF=0` bytes
  - Negative control: `--negative` -> exit `1` (`passed=59 failed=1`)
- Bundled (not re-executed in this packaging run): `check_independent_halin_evc.out` (`SUMMARY failed=0`), `verify_babu_ghosal_simoes_2612_38653_c99.out` (`PASS_ALL`), `babu_ghosal_simoes_2612_38653_halin_evc_lean4.out` (Lean checks arithmetic and finite certificates via `decide`, not planarity).
- Typesetting: 3-pass `pdflatex`, `Author: Henry Chan Jung`.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25620716
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
