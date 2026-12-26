# Build and Verification Record (1.0.1)

- **Version**: 1.0.1 (2026-12-17)
- **Previous version**: `10.5281/zenodo.25311136` (v1.0.0)
- **LaTeX engine**: `pdfTeX-1.40.24` (3-pass `pdflatex -interaction=nonstopmode main.tex`)
- **Output PDF**: `paper/main.pdf` — 7 pages, A4 (`595.276 x 841.89 pts`), 0 errors, 0 warnings, 0 overfull hboxes
- **PDF `/Title`**: `A Uniform Analytic Proof of the Odd-Redundancy Wall +1 Theorem: n_0(2m+1) <= 2^m+1 for All m >= 4 via Depth-10 Tangent Envelopes, Exact Subspace-Rigidity Completion, and Strength-3 MacWilliams Universality`
- **AST audit (`verification/verify_uniform_odd_wall_plus_one.py`)**: `floats=0`, `asserts=0`, `divs=0` (`/` and `//`), `int.bit_count=0`, argument-free and read-only (Python 3.9+ portable)
- **Dual-mode replay**:
  - `python3 -I -B verification/verify_uniform_odd_wall_plus_one.py` → exit 0, stdout SHA-256 `6147e71b1c031cef3b42dd46223465b4a321662e6be6bcac25cd838fdac2af9c`, ends in `ALL_CHECKS_PASSED: TRUE`
  - `python3 -I -B -O verification/verify_uniform_odd_wall_plus_one.py` → exit 0, stdout SHA-256 `6147e71b1c031cef3b42dd46223465b4a321662e6be6bcac25cd838fdac2af9c` (0-byte diff)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25398136
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
