# Verification Run Record

## Environment (Packaging Verification, 2026-12-26)
- Python 3 (isolated, no bytecode, no site, `-W error`)
- GCC (`-std=c99 -O3 -Wall -Wextra -Werror`)
- Lean 4: not installed in this packaging environment; prior Lean 4.35.0 run output is recorded in `data/lean_prior_run_output.txt`.

## Checks Executed
1. `python3 -I -S -B -W error scripts/verify_han_binary_form_hsop.py`: exit 0, 0 stderr bytes, `STATUS=ALL_PASS`, 64-bit digest `ac865f5f30b004bb`.
2. `python3 -I -S -B -O -W error scripts/verify_han_binary_form_hsop.py`: exit 0, 0 stderr bytes, 0-byte diff against non-optimized run.
3. `verify_han_binary_form_hsop_c99.c` compiled with `-std=c99 -O3 -Wall -Wextra -Werror`: exit 0, 0 stderr bytes, 0-byte diff against Python output.
4. Negative perturbation modes `--negative 1..4`: exit 1 in both Python and C99.
5. `python3 -I scripts/cutoff_check.py 400`: exit 0, `STATUS=PASS (n=3..400)`.
6. `python3 -I scripts/odd_lower_check.py 300 1200`: exit 0, `STATUS=PASS`.
7. `three_summand_check.py`: not re-executed in this short packaging pass; prior run output (`m <= 22`, 810,170 sets, `STATUS=PASS`) is preserved in `data/three_summand_check_output.txt`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25642657
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
