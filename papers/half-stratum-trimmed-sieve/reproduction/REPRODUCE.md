# Reproduction Guide

## 1. Exact-Integer Verification

Run the standalone zero-division, zero-float pure-integer verifier in both isolated strict mode and optimized mode:

```bash
python3 -I -S -B -W error verification/verify_half_stratum_trimmed_sieve.py
python3 -O verification/verify_half_stratum_trimmed_sieve.py
```

Both invocations must produce byte-identical standard output ending with `ALL_CHECKS_PASSED: TRUE`, zero bytes on stderr, and exit code `0`.

## 2. Negative Control and Unknown-Flag Rejection

```bash
python3 -I -S -B -W error verification/verify_half_stratum_trimmed_sieve.py --negative
python3 -I -S -B -W error verification/verify_half_stratum_trimmed_sieve.py --bogus
```

Both invocations must exit with status code `2`. The `--negative` mode constructs the `[263, 247, 3]` code at `r = 16` (`A_3(C) = 10795 >= 263`) and confirms that it refutes the superseded Version 1.0.1 claim `n_0(16) <= 164`.

## 3. Deterministic PDF Build

```bash
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
SOURCE_DATE_EPOCH=1798243200 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The resulting `main.pdf` matches `half-stratum-trimmed-sieve-1.0.2.pdf` byte-for-byte.
