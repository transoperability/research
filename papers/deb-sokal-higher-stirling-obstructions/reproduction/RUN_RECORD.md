# Run Record — Version 1.0.0 (December 23, 2026)

All three Python 3 verifiers passed dual-mode execution (`python3 -I -S -B -W error` and `python3 -I -S -B -O -W error`) with identical stdout, empty stderr, exit code 0, and fault-injection detection (`--negative` exit code 1):

- `verification/verify_base_obstructions.py` — PASS (dual-mode identical, `--negative` rc=1)
- `verification/verify_hermite5_quartic_hankel.py` — PASS (dual-mode identical, `--negative` rc=1)
- `verification/verify_cycle6_hurwitz_all_r.py` — PASS (dual-mode identical, `--negative` rc=1)

All three ISO C99 verifiers compiled cleanly with `gcc -std=c99 -O2 -Wall -Wextra -Werror` and exited with code 0:

- `verification/verify_base_obstructions.c` — PASS (rc=0)
- `verification/verify_hermite5_quartic_hankel.c` — PASS (rc=0)
- `verification/verify_cycle6_hurwitz_all_r.c` — PASS (rc=0)

Three Lean 4 pure-`Init` proof modules are bundled in `proof_files/` (`HigherStirlingObstructions.lean`, `Hermite5QuarticHankel.lean`, `Cycle6HurwitzAllR.lean`).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25556548
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25580443
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
