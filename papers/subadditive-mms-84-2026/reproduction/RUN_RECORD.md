# Clean-Room Verification & Build Record (Version 1.0.2)

- **Title:** Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations
- **Version:** 1.0.2
- **Concept DOI:** `10.5281/zenodo.25579389`
- **Previous Public Version (1.0.1):** `10.5281/zenodo.25579943`

## 1. LaTeX Compilation & PDF Metadata

- **Tool:** `pdflatex -interaction=nonstopmode main.tex` (3 passes, exit code `0`, `0` warnings, `0` overfull/underfull `\hbox`es)
- **Producer:** `pdfTeX-1.40.24`
- **CreationDate:** `Wed Dec 23 22:51:18 2026 UTC`
- **Pages:** `15`
- **Bytes:** `469589`
- **SHA-256 (`main.pdf`):** `0491c5d1ec8cd3f7f3f066b666ce8c6cc185a36d1e61c90ad4ad2081d37064bd`

## 2. Exact Integer Verification (`verify_subadditive_mms_84.py`)

Both isolated modes produced byte-identical output:

- `python3 -I -S -B -W error verify_subadditive_mms_84.py` -> `STATUS=PASS_ALL`, `TOTAL_FNV1A_64=430f3e32fe9fbbb3`
- `python3 -O -I -S -B -W error verify_subadditive_mms_84.py` -> `STATUS=PASS_ALL`, `TOTAL_FNV1A_64=430f3e32fe9fbbb3`
- Fail-closed negative modes: `--negative 1`, `--negative 2`, `--negative 3` all exited with status code `1`.

## 3. Integrity Manifest (`SHA256SUMS.txt`)

All release files are checksummed in `SHA256SUMS.txt` and verified in a clean-room unpack with `sha256sum -c SHA256SUMS.txt`.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25649351
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
