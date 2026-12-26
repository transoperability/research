# Reproduction Guide (Version 1.0.1)

## 1. Exact Mathematical Verification

Requires Python 3.9+ (standard library only, no third-party packages).

```bash
python3 -I -S -B -W error verify_kfoldquad.py > out_std.txt
python3 -I -S -B -O -W error verify_kfoldquad.py > out_opt.txt
diff -u out_std.txt out_opt.txt
python3 -I -S -B -W error verify_kfoldquad.py --full
python3 -I -S -B -W error verify_kfoldquad.py --negative   # expects exit code 2
python3 -I -S -B -W error verify_kfoldquad.py --bogus      # expects exit code 2
```

## 2. Deterministic PDF Compilation

Requires a standard TeX Live distribution with `pdflatex`.

```bash
export SOURCE_DATE_EPOCH=1798156800
export FORCE_SOURCE_DATE=1
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
sha256sum main.pdf
```

Expected SHA-256 of `Jung_2026_quarter-quadratic-universal-ceiling-all-parity.pdf`: `7afa9d453659454db34a70baf9737ccec672b0ce2fd057766e4ed2c38a1cb759` (601523 bytes).

## 3. Checksum Verification

```bash
sha256sum -c SHA256SUMS.txt
```
