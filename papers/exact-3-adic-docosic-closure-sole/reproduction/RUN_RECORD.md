# Run Record

- Identifier: MOD834385168331080533771857328695283-DOCOSIC 1.0.1
- Prior released version: 1.0.0 (https://doi.org/10.5281/zenodo.25542999, concept DOI https://doi.org/10.5281/zenodo.25542998)
- Date: 2026-12-24
- Modulus: 3^69 = 834385168331080533771857328695283 (M_D = 3^66 = 30903154382632612361920641803529)
- Block size: B = 3^14 = 4782969 (computed at r = 14: B S1 - B^2 e2 = 11 * 3^69 mod 3^72)
- Verifier: verification/verify_mod834385168331080533771857328695283_docosic.py
- Full run (`python3 -I -B`): `passed=77 failed=0` (exit code `0`, wall time `2m40.96s` / `~161 s`)
- Full stdout SHA-256: `10bc22f0803f053007a2c7ca1c05380c8b40b03b063d4d66f091a798e8f6b65a`
- Fast mode (`--skip-b`, both `-I -B` and `-I -B -O`): `SKIP_B passed=59 failed=0` (exit code `0`, `< 1 s`, 0-byte diff)
- Mutation controls implemented and tested:
  - `--mutate 1 --skip-b`: FAIL `c22_mod_D`, `SKIP_B passed=58 failed=1` (exit code `1`)
  - `--mutate 2 --skip-b`: FAIL `Q9_22_terms`, `SKIP_B passed=58 failed=1` (exit code `1`)
  - `--mutate 3`: perturbs `B14_BS1_minus_B2e2_mod_3p72` by `+1` (implemented; requires full `B = 3^14` loop)
  - `--bogus`: unknown argument rejected (exit code `2`)
- LaTeX build: `pdflatex` (2 passes), A4, 5 pages, 0 errors, 0 overfull `\hbox`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25622192
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
