# Reproduction Guide (Version 1.0.2)

## 1. Exact Integer/Rational Verification

Requirements: Python 3 standard library only (`fractions`, `sys`).

```bash
python3 -I -S -B -W error verify_apbox_frob.py > out_normal.txt
python3 -I -S -B -O -W error verify_apbox_frob.py > out_opt.txt
cmp out_normal.txt out_opt.txt
```

Expected stdout SHA-256: `d87d8b9cfc542117ede0df1ec841c5b55ce545676f6ea4ac0eb4bc6574fb3590` (0 bytes on stderr).

Negative and CLI guard checks (both must exit with status `2`):

```bash
python3 -I -S -B verify_apbox_frob.py --negative
python3 -I -S -B verify_apbox_frob.py --bogus
```

## 2. Deterministic PDF Build

```bash
export SOURCE_DATE_EPOCH=1798250400
export FORCE_SOURCE_DATE=1
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Verify checksums of all archived files (including the bundled `apbox_frob_boundary_1.0.2.pdf`):

```bash
sha256sum -c SHA256SUMS.txt
```
