# Run Record (Version 1.0.1)

- **Date (UTC):** 2027-01-01
- **Python Environment:** Python 3.11.2
- **LaTeX Engine:** `pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)`
- **Deterministic Build Environment:** `TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1`

## Verifier Execution

- **Script:** `verification/verify_sum_free_third_moment.py`
- **SHA-256:** `e1ba3ff375a1d8635b1e5373addf750439fbb9a644305a3c4039ce9722db2520`
- **Static AST Audit:** `floats=0`, `asserts=0`, `divs=0`, `imports=['sys']`, `from_imports=[]`
- **Normal Mode (`python3 -I -S -B -W error verification/verify_sum_free_third_moment.py`):**
  - Exit status: `0`
  - Final line: `ALL_CHECKS_PASSED`
  - Stdout length: `2946` bytes
  - Stdout SHA-256: `fefc8fc79cf4ad5b1a3e8b86b14544d58a6e206f4139eae32add48b7b04f50d7`
- **Optimized Mode (`python3 -O -I -S -B -W error verification/verify_sum_free_third_moment.py`):**
  - Exit status: `0`
  - Byte-identical to Normal Mode (`fefc8fc79cf4ad5b1a3e8b86b14544d58a6e206f4139eae32add48b7b04f50d7`)
- **Negative Controls & Fail-Closed CLI:**
  - `--negative 1`: exit `1` (`[12,6,>=3]` false-admissibility trap caught)
  - `--negative 2`: exit `1` (Fano `[7,3,4]` perturbed third-moment identity caught)
  - `--negative 3`: exit `1` (`w=3` `n0` threshold at `r=4` perturbation caught)
  - `--negative 4`: exit `1` (`MAJORANT_14_7_t13` S-majorant violation at `v=2` caught)
  - `--bogus`: exit `2` (unknown argument rejected fail-closed)

## Manuscript Deterministic Build

- **Source:** `paper/main.tex`
  - SHA-256: `691f79c6b9d405f5a87a6846240b59889b13686ef61366636ee7fc886d1c6e58`
- **Compiled PDF:** `paper/main.pdf`
  - Build command (3 passes in two independent clean directories):
    `TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex`
  - Bit-identical across independent rebuilds: `YES`
  - Log cleanliness: `0` warnings, `0` overfull/underfull hboxes, `0` undefined references
  - Pages / Geometry: `8` pages, A4 (`595.276 x 841.89 pts`)
  - Size: `436,118` bytes
  - SHA-256: `1e3dc49832577d754291ba69650c9798dd9e0fcc3a01bfda217b72fd1a0bf166`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25866986
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 129111 bytes, SHA-256 1e3dc49832577d754291ba69650c9798dd9e0fcc3a01bfda217b72fd1a0bf166. SHA256SUMS lists the deposited bytes.
