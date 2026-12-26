# Reproduction Instructions (Version 1.0.5)

## 1. Verify Archive Integrity

```bash
sha256sum -c SHA256SUMS.txt
```

All 9 listed archive files must report `OK`.

## 2. Run Pure-Integer Dual-Mode Verification

```bash
python3 -I -S -B -W error verification/verify_diophantine_crt48_even_wall.py > out_std.txt
python3 -I -S -B -O -W error verification/verify_diophantine_crt48_even_wall.py > out_opt.txt
cmp -s out_std.txt out_opt.txt && echo "DUAL_MODE_IDENTICAL"
```

Expected stdout (`212` bytes, SHA-256 `1733e0697d8dca0e2f22f85dd54051667aba082412ecb77cfb70c3790313404e`, 0-byte stderr):
- `VERIFICATION_PASSED`
- `total_checks : 93` (6 Sidon, 62 CRT-48, 4 Case 1, 3 Case 2, 12 Case 3, 6 base/sensitivity)

## 3. Run Adversarial Negative and Invalid-Flag Controls

```bash
python3 -I -S -B -W error verification/verify_diophantine_crt48_even_wall.py --negative
python3 -I -S -B -W error verification/verify_diophantine_crt48_even_wall.py --bogus
```

Both commands must exit with status `2`.

## 4. Deterministic PDF Compilation (`pdflatex`)

```bash
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode main.tex
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode main.tex
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode main.tex
```

The resulting `main.pdf` has 6 A4 pages, 0 warnings, and matches `crt48_repulsion_1.0.5.pdf` (417148 bytes, SHA-256 `590f47224508f62ea8d9e32becb2a09b29134ee8818aad471730d3891489fdf8`) under `pdfTeX-1.40.24`.
