# Run Record (1.0.1)

- Date: 2026-12-25
- Python: 3.11.2 (Linux-6.12.105+-x86_64-with-glibc2.36)
- Verifier: `verification/verify_mod125236737537878753441860054533045969266612127846243_tetratriacontic.py`
- Standard mode (`python3 -I -B verification/verify_mod125236737537878753441860054533045969266612127846243_tetratriacontic.py`): exit `0`, `PASSED=103 FAILED=0`, `VERIFY_STATUS=PASS`
- Optimized mode (`python3 -I -B -O verification/verify_mod125236737537878753441860054533045969266612127846243_tetratriacontic.py`): exit `0`, `PASSED=103 FAILED=0`, `VERIFY_STATUS=PASS`
- Dual-mode stdout identical: `YES`
- Verifier stdout SHA-256: `06a67b391ee4519757e3e3d041a9479ffdd9b5bf987b92867c94d73204988587`
- Negative mutation tests (`--mutate 1`, `--mutate 2`, `--mutate 3`): exit `1`, `VERIFY_STATUS=FAIL` (3/3 caught)
- Invalid CLI tests (`--foo`, `--mutate`, `--mutate 0`, `--mutate 4`, `--mutate abc`, `extra`): exit `2` with usage message on `stderr` (6/6 rejected)
- Figure generator: `paper/generate_fig.py` (unchanged; `pathlib.Path` only)
- Manuscript build: `pdflatex` (3 passes) -> `paper/main.pdf` (4 pages, 350,609 bytes, zero warnings)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25627296
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
