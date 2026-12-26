# Run Record

- **Title**: The Second Pentatriacontic Level Modulo $3^{108}$: The 14-Entry $Q_9(\sigma)^{35}$ Lift to $40/50$, the Penultimate Defect-Free Ceiling of the $B_{22}$ Engine, and Frozen Septuple Closure ($406/406$)
- **Version**: 1.0.2 (24 December 2026)
- **Concept DOI**: `10.5281/zenodo.25541148` · **Prior v1.0.0**: `10.5281/zenodo.25541149` (ZIP SHA-256 `c72276f166467bf1bf570c4754aa21b0e9e8822ea0645390bbfdb764d3373e36`)
- **Modulus**: $3^{108} = 3381391913522726342930221472392241170198527451848561$
- **Difference modulus**: $3^{105} = 125236737537878753441860054533045969266612127846243$
- **LaTeX Build**: 2-pass `pdflatex -interaction=nonstopmode main.tex` → exit `0`, 0 errors, 0 Overfull `\hbox`, 0 undefined references
- **PDF Output**: `paper/main.pdf` — 4 pages, A4 (`595.276 x 841.89 pts`), `349,667` bytes, SHA-256 `262e6e6caa9cfe8634486266b9394f6b6206dfaec7480f45f259c5731ed529ba`
- **Verifier**: `verification/verify_mod3381391913522726342930221472392241170198527451848561_pentatriacontic.py`
  - Pure Python stdlib (`math`, `sys`), read-only, zero floats/asserts/eval/exec/file writes
  - Dual-mode check (`-I -B` vs `-I -B -O`): exit `0`, 0-byte stderr, 0-byte diff
  - Checks passed: `104/104 PASS` (`PASSED=104 FAILED=0`, `VERIFY_STATUS=PASS`)
  - Stdout SHA-256: `860f2c4c35b8e409a8d021a6076f73b5091e911846140a98ad1880b455d1a6f3`
  - Mutation checks (`--mutate 1`, `--mutate 2`, `--mutate 3`, `--negative`): all `PASSED=103 FAILED=1`, exit `1`; invalid argument (`--bogus`): exit `2`
- **Figure**: `paper/fig1_pentatriacontic_3p108.pdf` (unchanged from v1.0.0)
- **External Release Status**: `EXTERNAL_RELEASE: candidate at submission (released as 1.0.2)`

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25617858
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
