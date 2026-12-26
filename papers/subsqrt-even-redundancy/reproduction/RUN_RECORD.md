# Clean-Room Verification Record (Version 1.0.2)

- Package: Breaking the 2^((r-1)/2) Barrier at Even Redundancy (Version 1.0.2)
- Previous version: doi:10.5281/zenodo.25549039 (v1.0.1; concept: doi:10.5281/zenodo.25314384)
- Date (UTC): 2026-12-24
- Python runtime: Python 3.11.2
- Verifier: `verify_subsqrt_even_redundancy.py` (byte-identical to v1.0.1, SHA-256 `1356c3d9d344054ea77cc6a36ae61baa9f8e89d49626da6441a685d2df638e50`)

## Verification Commands and Outcomes

1. Standard isolated mode:
   `python3 -I -S -B -W error verify_subsqrt_even_redundancy.py`
   - Exit code: `0`
   - Stderr: empty
   - Stdout bytes: `670`
   - Stdout SHA-256: `39ec38426a2b987a9d15515aef8db4a7e98a9ac6218422ede9a857cb4f19a017`
   - Final line: `ALL_CHECKS_PASSED: TRUE`

2. Optimized isolated mode:
   `python3 -O -I -S -B -W error verify_subsqrt_even_redundancy.py`
   - Exit code: `0`
   - Stderr: empty
   - Byte-identical to standard mode: `IDENTICAL`

3. Negative control mode:
   `python3 -I -S -B -W error verify_subsqrt_even_redundancy.py --negative`
   - Exit code: `2`
   - Stdout: `NEGATIVE_CONTROL_DETECTED: r=16 floor(2^7.5)+3=184 (gain=9), falsifying v1.0.0 Table 2 typo 183 (gain=8)`

4. LaTeX build:
   - 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
   - Output: `main.pdf` (9 pages, A4, 0 warnings, 0 overfull/underfull boxes)

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25648703
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
