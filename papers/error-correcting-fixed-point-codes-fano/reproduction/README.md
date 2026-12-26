# Error-Correcting Fixed-Point Codes, the Fano-Simplex Threshold, and Exponential Fixed-Point Bounds for Asymmetric-Kernel Non-Contingency

**Version:** 1.0.0  
**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)

## Contents

- `asymmetric-kernel-fixed-point-codes-1.0.0.pdf`: Compiled paper PDF (byte-identical to the standalone release PDF).
- `paper/main.tex`: LaTeX source of the manuscript.
- `paper/fig_fixed_point_codes.pdf`: Publication figure (bounds and Fano-Simplex $F_7$ structure).
- `verification/verify_fixed_point_codes.py`: Standalone pure-integer Python 3 verifier (zero floats, zero division/modulo operators, zero OS/file-I/O imports, zero `assert` statements).
- `verification/expected_output.txt`: Reference stdout of `verify_fixed_point_codes.py` (`ALL_CHECKS=PASS`, certifying all 59,809 labeled oriented graphs on $1 \le n \le 5$ including the exact count of 5,670 maximizers at $n=5$, $F_6$, $F_7$, $F_7 \sqcup F_7$, and the projective Simplex family $F_{15}, F_{31}, F_{63}$).
- `CITATION.cff`: Machine-readable citation metadata.
- `manifest.json`: File inventory and SHA-256 digests.
- `SHA256SUMS.txt`: SHA-256 checksums for all bundled files.

## Reproduction

Verify checksums:

```bash
sha256sum -c SHA256SUMS.txt
```

Run the dual-mode pure-integer verifier and confirm byte-identical stdout with empty stderr:

```bash
python3 -I -S -B -W error verification/verify_fixed_point_codes.py > out_norm.txt
python3 -I -S -B -W error -O verification/verify_fixed_point_codes.py > out_opt.txt
cmp -s out_norm.txt out_opt.txt
cmp -s out_norm.txt verification/expected_output.txt
```

Confirm nonzero exit code (2) on `--negative` and unknown flags:

```bash
python3 -I -S -B -W error verification/verify_fixed_point_codes.py --negative
python3 -I -S -B -W error verification/verify_fixed_point_codes.py --bogus
```

Compile the manuscript deterministically:

```bash
cd paper
SOURCE_DATE_EPOCH=1798243200 pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1798243200 pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641093
