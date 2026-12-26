# Reproducing the Manuscript and Verification Output

## 1. Verify Archive Integrity

```bash
sha256sum -c SHA256SUMS.txt
```

## 2. Run the Exact Integer Verifier

The verifier uses only Python arbitrary-precision integer arithmetic (`-I -S -B -W error`), with zero floating-point operations, zero division or modulo operators, and zero filesystem or reflection calls.

```bash
python3 -I -S -B -W error verification/verify_coset_floor_even_wall.py > /tmp/out_normal.txt
python3 -I -S -B -O -W error verification/verify_coset_floor_even_wall.py > /tmp/out_opt.txt
cmp -s /tmp/out_normal.txt /tmp/out_opt.txt
```

Negative and mutation controls (`--negative` exits `2`, `--mutate` exits `1`, `--bogus` exits `2`):

```bash
python3 -I -S -B -W error verification/verify_coset_floor_even_wall.py --negative
python3 -I -S -B -W error verification/verify_coset_floor_even_wall.py --mutate
python3 -I -S -B -W error verification/verify_coset_floor_even_wall.py --bogus
```

## 3. Deterministic PDF Build

Compiled with `pdfTeX-1.40.24` (three passes) under fixed UTC timestamp:

```bash
export SOURCE_DATE_EPOCH=1798243200
export FORCE_SOURCE_DATE=1
export TZ=UTC
mkdir -p build
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
done
```
