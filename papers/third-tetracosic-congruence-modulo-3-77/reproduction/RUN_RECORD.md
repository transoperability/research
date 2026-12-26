# Run Record

- Target: MOD5474401089420219382077155933569751763-TETRACOSIC (1.0.2)
- Date: 2026-12-24
- Precision: M_Y = 3^77, M_D = 3^74, block engine B = 3^16 = 43046721
- Verification: dual-mode pure standard library (fractions, math, sys), read-only, zero floats, deterministic across `-I -B` and `-I -B -O` (`passed=87 failed=0`, 0-byte diff, stdout SHA-256 `70ab1451522c07d75a27899e897a6de529a824cbc6ad0e6550be4fd746ce386b`).
- Mutation checks: `--mutate 1` (`c24_u27`), `--mutate 2` (`Q27_24_gaps`), `--mutate 3` (`B16_defect_mod_3p78`), and `--negative` (alias for `--mutate 1`) each exit `1` (`passed=86 failed=1`). Unknown arguments exit `2`.

## Revision note (1.0.2)

- Full self-contained definitions added in Section 1, proof added for Theorem 1, alternating tower coincidence scoped to `h = 77` (`u = 2`), `Q3_24`/`Q9_24` cascade checks and exact-divisibility gates added, block/tower notation defined, unproven `v_3 = 79` ceiling removed, citations updated to Kummer (1852) and Morita (1975).
- Concept DOI: https://doi.org/10.5281/zenodo.25542304 (prior v1.0.0: https://doi.org/10.5281/zenodo.25542305)
- Typeset cleanly with 2-pass `pdflatex` (5 A4 pages, 0 errors, 0 Overfull `\hbox`).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25612526
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
