# Verification Run Record

- **Package / Version:** `1.0.1` (`2026-12-25`)
- **Concept DOI:** `10.5281/zenodo.25540912`
- **Previous version (v1.0.0):** `10.5281/zenodo.25540913` (archived ZIP SHA-256 `90507ef4e22a5bd3ae86dd466cc200ad05a58ea7e16d9f3157763c70d1a08233`, deposited PDF `127,616` bytes)
- **Modulus:** `M_Y = 3^112 = 273892744995340833777347939263771534786080723599733441` (`M_D = 3^109`, `N_SERIES = 120`)
- **Verifier:** `verification/verify_mod273892744995340833777347939263771534786080723599733441_hexatriacontic.py`
- **Command:** `python3 -I -B` vs `python3 -I -B -O`
- **Result:** `PASSED=84 FAILED=0`, `VERIFY_STATUS=PASS`, `DUAL_MODE_DIFF=0`, `0`-byte stderr
- **Stdout SHA-256:** `7110a581d9fb91de690c5093a36252dae6155eb8c11b46d96b0469a99c41d94f`
- **Mutation controls:** `--mutate 1` (`rc=1`, `83/1`), `--mutate 2` (`rc=1`, `79/5`), `--mutate 3` (`rc=1`, `83/1`)
- **CLI rejection controls:** `--mutate 99` (`rc=2`), `--mutate x` (`rc=2`), `--bogus` (`rc=2`)
- **PDF build:** `3` pages, A4 (`595.276 x 841.89 pts`), `353,435` bytes (`pdflatex` 3-pass `rc=0`, 0 errors, 0 warnings, 0 overfull/underfull boxes)
- **Hygiene:** 0 forbidden tokens, `FIG_IMPORT_OS: False`, 0 `-rc` suffixes on Page 1.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618305
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
