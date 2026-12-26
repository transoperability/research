# Reproducing Version 1.0.3

## 1. Pure-Integer Verification (510 Exact Checks)

Run the standalone verifier under strict isolated Python modes:

```bash
python3 -I -S -B -W error verification/verify_linear_weighted_even_wall.py
python3 -I -S -B -O verification/verify_linear_weighted_even_wall.py
```

Both commands produce byte-identical `VERIFICATION_PASSED` stdout (265 bytes, `total_checks : 510`) with empty stderr.

Adversarial and CLI checks (both exit with status 2):

```bash
python3 -I -S -B verification/verify_linear_weighted_even_wall.py --negative
python3 -I -S -B verification/verify_linear_weighted_even_wall.py --bogus
```

## 2. Deterministic PDF Compilation

Compile `main.tex` with three passes of `pdflatex` using fixed timestamp metadata:

```bash
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The resulting `main.pdf` is byte-identical to `linear-weighted-even-wall-1.0.3.pdf` with zero LaTeX warnings.

## 3. Checksum Verification

```bash
sha256sum -c SHA256SUMS.txt
```
