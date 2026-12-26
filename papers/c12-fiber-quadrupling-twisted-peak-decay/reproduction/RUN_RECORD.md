# Run Record (v1.0.1)

- **Date:** 2026-12-21
- **Baseline:** `10.5281/zenodo.25460444` (v1.0.0)
- **Changes:** Applied terminology and metadata corrections from post-release review (`quadrupling` -> `lengthening` / `extension`, `L_z = 9 -> 12`, factor `4/3`; `(9/12)^2 = 9/16` ladder compression; `thm:c12-ext`; `tab:c12-ext`; updated filenames and `verify.py` docstring).
- **Code check:** `verify.py` AST (excluding module docstring) is identical to v1.0.0. Full `verify.py` replay (~6 min per mode) was not re-executed in this patch round; `c12_fiber_3d_witnesses.json` is byte-identical to v1.0.0.
- **Typesetting:** Two-pass `pdflatex` compilation verified on 2/2 pages with visual inspection.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25488499
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
