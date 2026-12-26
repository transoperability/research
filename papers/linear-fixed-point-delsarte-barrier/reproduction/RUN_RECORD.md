# Run Record — Version 1.0.3

- **Manuscript**: *An Explicit Rate-1/2 Real-Code Barrier to Multi-Degree Delsarte–Farkas Bounds and Componentwise Dual Weight-3 Packing for Linear Boolean Fixed-Point Codes*
- **Author**: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Version**: 1.0.3
- **Concept DOI**: `10.5281/zenodo.25314321`
- **Previous Version DOI (v1.0.2)**: `10.5281/zenodo.25616810`
- **Environment**: Python 3.11.2; pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)

## 1. Exact Integer Verification (`verification/verify_delsarte_barrier.py`)

- **Script SHA-256**: `7009b270731d694dce705b0f4a2826ed6fab2f0ecf248007a1f410a1c018c3f6`
- **Primary run**: `python3 -I -S -B -W error verification/verify_delsarte_barrier.py` → exit code `0`, stderr `0` bytes.
- **Optimized run**: `python3 -I -S -B -O -W error verification/verify_delsarte_barrier.py` → exit code `0`, stderr `0` bytes.
- **Byte-identical stdout SHA-256**: `c9b73e13915b4a438ef93fd4d4147df0c5df452ff37f566a5464b9c20345f856`
- **Control modes**:
  - `--negative` → exit code `2` (expected fail-closed negative witness)
  - `--mutate 1` → exit code `1` (perturbed `A_3(C_4^perp)` witness caught)
  - `--mutate 2` → exit code `1` (perturbed LP `(24,13)` witness caught)
  - `--bogus` → exit code `2` (unknown CLI flag rejected)

## 2. LaTeX Build (`paper/main.tex`)

- **Passes**: 3 passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- **Diagnostics**: 0 warnings, 0 undefined references/citations, 0 overfull/underfull hboxes
- **Deposited PDF**: `paper/Jung_2026_linear-fixed-point-delsarte-barrier_1.0.3.pdf`
- **Pages**: 9 (A4)
- **PDF Size**: 510362 bytes
- **PDF SHA-256**: `30ad6b4429ecca121cb6dc1bca89eebc5b26e95c2fb62d04f7f42c3f9a0d5983`

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25650313
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
