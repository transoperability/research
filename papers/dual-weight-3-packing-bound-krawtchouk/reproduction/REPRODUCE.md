# Reproducing the Manuscript and Verification Output

## 1. Verify Archive Integrity

```bash
sha256sum -c SHA256SUMS.txt
```

## 2. Run the Exact Integer Verifier

The verifier uses only Python standard integer arithmetic (`-I -S -B -W error`), with no floating-point operations, no division, no filesystem or OS calls, and no `assert` statements.

```bash
python3 -I -S -B -W error verification/verify_krawtchouk_packing.py > /tmp/out_normal.json
python3 -I -S -B -O -W error verification/verify_krawtchouk_packing.py > /tmp/out_opt.json
cmp -s /tmp/out_normal.json /tmp/out_opt.json
cmp -s /tmp/out_normal.json verification/out_normal.json
```

Negative controls (both commands must exit with status `2`):

```bash
python3 -I -S -B -W error verification/verify_krawtchouk_packing.py --negative
python3 -I -S -B -W error verification/verify_krawtchouk_packing.py --bogus
```

## 3. Deterministic PDF Build

Compiled with `pdfTeX-1.40.24` (three passes) under fixed UTC timestamp:

```bash
export SOURCE_DATE_EPOCH=1798243200
export FORCE_SOURCE_DATE=1
export TZ=UTC
mkdir -p build
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build paper/main.tex
done
```
