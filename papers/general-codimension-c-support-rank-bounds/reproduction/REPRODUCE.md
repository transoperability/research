# Reproduction Guide — SELF-25065147-H19 (1.0.0)

## 1. Exact Integer Verification (Zero-Float, Zero-Division, AST-Audited)
```bash
python3 -I -B verification/verify_delsarte_farkas.py > verification/out_normal.json
python3 -I -B -O verification/verify_delsarte_farkas.py > verification/out_opt.json
diff -u verification/out_normal.json verification/out_opt.json
```
Expected: `0`-byte diff, `"ast_audit": "OK"`, all four multi-degree Delsarte-Farkas certificates strictly eliminated (`strictly_eliminated: true`), exact witnesses `E13` (`32`), `F7_x2` (`64`), `F7_x2_plus_K1` (`64`), and all three negative controls (`NC1`, `NC2`, `NC3`) passing.

## 2. Deterministic PDF Compilation
```bash
cd paper
SOURCE_DATE_EPOCH=1765756800 pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1765756800 pdflatex -interaction=nonstopmode -halt-on-error main.tex
```
Rebuilding into a clean temporary directory with the same `SOURCE_DATE_EPOCH` yields a byte-identical PDF (`PDF_BYTE_IDENTICAL=YES`).
