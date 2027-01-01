# Verification Run Record

- Manuscript: *Covering-Array Ceilings for Superquadratic Random-Oracle Quantum Speedups* (`1.0.1`)
- Date: 2026-12-31
- Script: `verify_random_oracle_ceiling.py` (pure Python stdlib, zero external dependencies; exact rational arithmetic for T1, T2 peak checks, T3, T4, T5, and IEEE-754 float exhaustive scan plus tail check with relative slack >= 3e-3 for T2b)
- Script SHA-256: `7eead4f17081c9a52fc14d83eb77406895ec8ecaa380951da4f30302d9c79d5e`
- Dual-mode commands (from the top-level directory):
  - `python3 -I -B verify_random_oracle_ceiling.py` -> exit code `0`
  - `python3 -I -B -O verify_random_oracle_ceiling.py` -> exit code `0`
  - Output diff: empty (byte-identical stdout)
- Stdout SHA-256: `5d36f5d51b260599dd4cab467332a443d1e323544e623810cfcef68eb0b09e04`
- Key output line: `T2B_CEILINGS=PASS bal_max=2.4904e-05 unopt_max=1.0233e-06`
- Summary: `ALL_CHECKS=PASS`
- Negative controls:
  - `--negative 1` -> exit code `1`
  - `--negative 2` -> exit code `1`
  - `--negative 3` -> exit code `1`
  - `--negative 4` -> exit code `1`
  - `--bogus` -> exit code `2`
- Primary reference: Andrew M. Childs and Amin Shiraz Gilani, *A Superquadratic Quantum Speedup in the Random Oracle Model*, `arXiv:2612.41299v1 [quant-ph]` (24 Dec 2026)
- Typesetting: `pdflatex` (3 passes), 5 pages A4, 0 errors, 0 undefined references, 0 overfull hboxes.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25856644
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 151636 bytes, SHA-256 984e82a25b77304de07643cb42b8f014a4a342ac6bdb38297687f7b31d31b39a. SHA256SUMS lists the deposited bytes.
