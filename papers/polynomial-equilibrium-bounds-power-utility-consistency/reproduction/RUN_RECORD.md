# Build and Verification Record (Version 1.0.1)

## Manuscript Build
- Source: `main.tex`
- Compiler: `pdflatex` (`pdfTeX-1.40.24`), 3 passes (`-interaction=nonstopmode -halt-on-error`)
- Warnings / Overfull / Underfull boxes: `0`
- Output PDF: `rdws_polynomial_consistency_1.0.1.pdf`
- Pages: `8` (A4, `595.276 x 841.89 pts`, PDF version `1.5`)
- File size: `459,362` bytes
- CreationDate / ModDate: `Wed Dec 23 23:11:50 2026 UTC`
- PDF SHA-256: `129128df5fd897cc8da6e799ccdbc5c780a3ddd4559a08d2ec933269b9e34d3d`
- Previous public version (1.0.0): `doi:10.5281/zenodo.25578829`
- Revision basis: post-release review of Version 1.0.0

## Exact Rational Verification
- Script: `scripts/verify_rdws_bounds.py` (Python standard library only, zero floats, zero `assert` statements)
- Command 1: `python3 -I -S -B -W error scripts/verify_rdws_bounds.py` -> exit `0`
- Command 2: `python3 -O -I -S -B -W error scripts/verify_rdws_bounds.py` -> exit `0` (byte-identical to Command 1)
- Command 3: `python3 -I -S -B -W error scripts/verify_rdws_bounds.py --negative` -> exit `2` (`4/4` traps rejected)

### Verified Output Summary
- `CHECK1_POLY_KERNELS: PASS | h2(2/3) in [3/4,1] (ratio 4/3); h3(3/4) in [14/25,1] (1172^2=1373584 > 1373125=325^2*13, sharp 1.78479 < 25/14)`
- `CHECK2_PHI_C_LOWER_BOUND: PASS | d=2,L=2(n=7): Phi_c unique min ratio=36/25 (>4/3), Phi^(2/3) ratio=1 (exact PNE); Prop 3 L=15d checks pass (d=2..6)`
- `CHECK3_Q89_AND_Q1_CONTROL: PASS | W89 full-availability (4096 profiles): q=8/9 PNE=0, q=1 control PNE=1`
- `CHECK4_QHALF_AND_Q2: PASS | q=1/2 6-step improvement cycle verified; q=2 restricted PNE=0/16`
- `OVERALL: PASS (4/4 exact rational checks)`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25651351
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
