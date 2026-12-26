# Verification and Build Run Record (Version 1.0.2)

- **Manuscript:** Contiguous-Arc Mixed-Minor Law, Dual-Pivot Product Identity, and Jacobi-Free Column Collapse for Signed $m$-Cycles
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Concept DOI:** `10.5281/zenodo.25308907` (`v1.0.0`: `10.5281/zenodo.25308908`, `v1.0.1`: `10.5281/zenodo.25548666`)
- **Verification Script:** `verification/verify.py` (pure-integer / `fractions.Fraction` arithmetic, read-only, AST audit `(0, 0, 0, 0, 0, 0, 0)`)
- **Witness Data:** `witnesses/arc_witnesses.json`
- **Dual-Mode Execution (`python3 -I -B` vs `python3 -I -B -O`):**
  - Output: `CYCLE_ARC_PASS non_contig=132 arc_law=372 dual_pivot=186 collapse_m3=240 collapse_m4=1152 surv2x2=62/76/80 witness=3 singleton_unique=1`
  - stdout SHA-256: `7b430b529c249636b15da3cbf5af9d3f98b266b5d847614fb864b2ab850ac426`
  - Parity: `DIFF=0` (`rc=0/0`, empty stderr)
- **Negative Control CLI Check:** `python3 -I -B verification/verify.py --negative` exited with code `1` (`ARC_M_MISMATCH`).
- **Deterministic LaTeX Build:**
  - Engine: `pdflatex` (3 passes)
  - Output: `paper/main.pdf` (**5 pages**, Letter, `295,375` bytes, SHA-256 `a76451eb2168e393dfe3354670c73493800a033519665604b2d3144e6621a88e`)
  - Diagnostics: 0 Overfull `\hbox`, 0 Underfull `\hbox`, 0 Undefined references, 0 warnings.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25617495
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
