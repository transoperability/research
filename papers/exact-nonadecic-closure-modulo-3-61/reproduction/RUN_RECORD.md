# Run Record (1.0.1)

- Date: 2026-12-25
- Python: 3.11.2 (Linux-6.12.105+-x86_64-with-glibc2.36)
- Verifier: `verification/verify_mod127173474825648610542883299603_nonadecic.py`
- Standard mode (`python3 -I -B verification/verify_mod127173474825648610542883299603_nonadecic.py`): exit `0`, `passed=75 failed=0` (~53.6 s wall time, dominated by the `B = 3^13` loop)
- Optimized mode (`python3 -I -B -O verification/verify_mod127173474825648610542883299603_nonadecic.py`): exit `0`, `passed=75 failed=0`
- Dual-mode stdout identical: `YES`
- Verifier stdout SHA-256: `3fdf2b283436d2a85d92532ca120089f8d1f5a7d2ddf3ea7232816dd9106b996`
- Single-mutation tests:
  - `--mutate 1`: exit `1`, `FAIL: c19_mod_D (got=348898422018240358142341014, expected=348898422018240358142341015)`, `passed=74 failed=1`
  - `--mutate 2`: exit `1`, `FAIL: octadecic_only_mismatches (got=66, expected=65)`, `passed=74 failed=1`
  - `--mutate 3`: exit `1`, `FAIL: B13_BS1_mod_3p61 (got=121657824545616343558202966487, expected=121657824545616343558202966488)`, `passed=74 failed=1`
- Invalid CLI tests (`--foo`, `--mutate`, `--mutate 0`, `--mutate 4`, `--mutate abc`, `extra`): exit `2` with usage on `stderr` (6/6 rejected)
- Figure generator: `paper/generate_fig.py` (unchanged; matplotlib/numpy only, no system path imports)
- Manuscript build: `pdflatex` (3 passes) -> `paper/main.pdf` (5 pages, 372,880 bytes, zero warnings)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25627789
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
