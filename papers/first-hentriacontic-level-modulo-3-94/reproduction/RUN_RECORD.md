# Run Record — 1.0.0 (2026-12-22)

- Environment: Python 3 stdlib (`math`, `sys`), zero floating-point ops, read-only verifier.
- Command 1: `python3 -I -B verification/verify_mod706965049015104706497203195837614914543357369_hentriacontic.py` -> `rc=0`, `PASSED=90 FAILED=0`, wall time `3.388 s`.
- Command 2: `python3 -I -B -O verification/verify_mod706965049015104706497203195837614914543357369_hentriacontic.py` -> `rc=0`, `DIFF=0`.
- Stdout SHA-256: `c8edfac869b33a6842f4bb2e304c2c5a1ab6c1c11d75d181fada9d8c7f132201`.
- Negative controls: `--mutate 1` (`rc=1`), `--mutate 2` (`rc=1`), `--mutate 3` (`rc=1`).
- Zero-leak hygiene check: clean.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25509041
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
