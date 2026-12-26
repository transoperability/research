# Reproducibility Guide (Version 1.0.1)

## 1. Pure-Integer Verification (Zero Floats, Zero True Division)

Run the standalone verifier under standard and optimized isolated Python modes:

```bash
python3 -I -S -B verify_all_redundancy_phase_transition.py
python3 -O -I -S -B verify_all_redundancy_phase_transition.py
```

Both invocations produce byte-identical stdout ending with:

```text
ALL_VERIFICATION_CHECKS_PASSED=149
FINAL_STATUS=PASS
```

To verify the explicit $r = 6$ negative control (exits with status 1):

```bash
python3 -I -S -B verify_all_redundancy_phase_transition.py --negative
```

## 2. Figure and Manuscript Compilation

```bash
python3 generate_figures.py
pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
```

## 3. Checksum Verification

```bash
sha256sum -c SHA256SUMS.txt
```
