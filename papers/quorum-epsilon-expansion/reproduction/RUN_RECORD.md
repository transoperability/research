# Run Record (1.0.1)

- Build: 2-pass `pdflatex` clean compilation (A4, zero errors).
- Python verifier: `python3 -I -S -B -W error verification/verify.py` and `python3 -I -S -B -O -W error verification/verify.py` -> both exit 0, empty stderr, byte-identical stdout.
- Negative control: `python3 -I -S -B verification/verify.py --negative` -> exit 1 (mutates a single Theorem 1 assertion at n=3, r=1, k=2).
- AST hygiene: `float_lit=0`, `float_call=0`, `assert_stmt=0`, `div_op=0`, `floordiv_op=0`, `eval_exec_imp=0`, stdlib-only imports.
- C99 verifier: `raw/verify_quorum.c` compiled with `gcc -std=c99 -O2 -Wall -Wextra` -> exit 0, `QUORUM_EXPANSION C99 VERIFICATION: PASS_ALL` (fractions printed unreduced).
- Concept DOI: https://doi.org/10.5281/zenodo.25547769 (prior version 1.0.0: https://doi.org/10.5281/zenodo.25547770).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25617314
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
