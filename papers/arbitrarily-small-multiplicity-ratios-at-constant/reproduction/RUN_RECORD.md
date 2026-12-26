# Build and Verification Run Record (Version 1.0.4)

- **Title:** Arbitrarily Small Multiplicity Ratios at Constant Apéry Height Five: Zero-Gap Odd Realization, Gap-One Even Realization, and k-Block Invariance
- **PDF:** `smallratio_1.0.4.pdf` (17 pages A4, 504150 bytes, SHA-256 `7437d9dc2720b899df35f87b94c9f764c7c310ec2e4657b969a98d034c73169d`, 3-pass `pdflatex`, 0 warnings, 0 overfull/underfull boxes)
- **Verifier:** `verify_smallratio.py` (20,076 bytes, SHA-256 `bc2313f5644a369694d95adb6047954ac871549ba431b991575aca8769a984a6`, Python 3.11.2, pure exact integer/Fraction arithmetic, AST: 0 floats, 0 `assert` statements)

## Dual-Mode Exact Verification (`-I -S -B -W error` vs `-O -I -S -B -W error`)

All modes produced byte-identical stdout across standard and `-O` invocations with empty stderr:

- `--smoke`: exit `0`, 731 bytes, stdout SHA-256 `7c8cef978e7b604da9deb43944ed08b3e734e2e9d4a8d1f252bc0d879dd45440` (`OVERALL: PASS`)
- `--audit`: exit `0`, 277 bytes, stdout SHA-256 `941e65b254c1c1d5595b5bde53539bfdc759d23cc1c05bbf2d8bb0ce494fbd89` (`OVERALL: PASS`)
- `--self-test`: exit `0`, 291 bytes, stdout SHA-256 `3cf5dc856bfd1b845b03f519479a135cf31e37119c016f2db6bb6720debd0adc` (`OVERALL: PASS`)
- `--negative`: exit `2`, 105 bytes, stdout SHA-256 `e81add06ea0cbeb108ffa6d6bb578099a0fe9ad443ff75ca88ff3d969c730127` (`NEGATIVE_CONTROL_DETECTED: kunz_fail(3,21)->24`)

*(Note: `--full` (~7 min) was not re-run in this build; `verify_smallratio.py` is byte-identical to v1.0.1–v1.0.3 where `--full` passed with exit 0.)*

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25593381
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
