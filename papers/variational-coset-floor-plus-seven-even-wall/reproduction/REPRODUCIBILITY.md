# Reproducibility Guide

## 1. Pure-Integer Dual-Mode Verification

Run the standalone pure-integer verifier (zero floats, zero true-division operators, AST-audited) under both standard and optimized isolated Python modes:

```bash
python3 -I -S -B verify_variational_plus_seven.py > out_std.txt
python3 -I -S -B -O verify_variational_plus_seven.py > out_opt.txt
diff -u out_std.txt out_opt.txt
cat out_std.txt
```

Expected final lines:
- `AST_ZERO_FLOAT_AUDIT=PASS`
- `THEOREM_1_1_VARIATIONAL_C3_42=PASS`
- `THEOREM_1_2_UNIFORM_PLUS_SEVEN_MEASURE_1_3=PASS`
- `THEOREM_1_3_FINITE_RECORDS_7_OF_24=PASS`
- `SHARPNESS_NEGATIVE_CONTROLS_4=PASS`
- `ALL_VERIFICATION_CHECKS_PASSED=317`
- `FINAL_STATUS=PASS`

## 2. Vector Figure

`fig1_variational_plus_seven.pdf` is bundled directly as a pre-rendered vector PDF (unchanged from Version 1.0.0).

## 3. Manuscript Compilation

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Compiles `main.pdf` cleanly with zero LaTeX warnings and zero overfull boxes.

## 4. Integrity Verification

```bash
sha256sum -c SHA256SUMS.txt
```

All bundled release files listed in `SHA256SUMS.txt` must return `OK`.
