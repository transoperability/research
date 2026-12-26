# Build and Verification Record

## Manuscript Build

- File: `rdws_polynomial_consistency_1.0.0.pdf`
- Compiler: `pdflatex` (3 passes, zero warnings, zero overfull/underfull boxes)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Wed Dec 23 17:55:28 2026 UTC`
- Pages: 7
- Size: 438230 bytes
- SHA-256: `890fbd12d1ac8f2f1b74b70eae1cf0a32cba6d8ee4e9f8dd015687ab33159997`

## Exact Rational Verification

- Script: `scripts/verify_rdws_bounds.py`
- SHA-256: `fad2b728a160b2735e7f5e3e8580add72d5cb2ac411632a8f3a57026261054b1`
- Modes tested: `python3 -I -S -B -W error` and `python3 -O -I -S -B -W error`
- Byte-identical stdout across standard and `-O` modes: YES
- Negative control (`--negative`): exit code `2` (4/4 perturbed traps rejected)

### Verifier Output

```text
CHECK1_POLY_KERNELS: PASS | h2(2/3) in [3/4,1] (ratio 4/3), h3(3/4) in [14/25,1] (ratio 25/14)
CHECK2_PHI_C_LOWER_BOUND: PASS | d=2,L=2(n=7): Phi_c unique min ratio=36/25 (>4/3), Phi^(2/3) ratio=1 (exact PNE)
CHECK3_Q89_AND_Q1_CONTROL: PASS | W89 full-availability (4096 profiles): q=8/9 PNE=0, q=1 control PNE=1
CHECK4_QHALF_AND_Q2: PASS | q=1/2 6-step improvement cycle verified; q=2 restricted PNE=0/16
OVERALL: PASS (4/4 exact rational checks)
```

## Source File Checksums

- `main.tex`: `42f2bc8bc2508ea8a02d1bdb562032e62023e8657be02192a8a384a21759d32b`
- `CITATION.cff`: `36f14fafa9fa98e7db2ff8e20aa968c96f7a017dd8cee225c721418895a9f0ab`
- `scripts/verify_rdws_bounds.py`: `fad2b728a160b2735e7f5e3e8580add72d5cb2ac411632a8f3a57026261054b1`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25578829
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
