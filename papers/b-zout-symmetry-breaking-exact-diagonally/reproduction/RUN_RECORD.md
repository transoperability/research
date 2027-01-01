# Run Record — Bezout Symmetry Breaking and $S_p \times S_q$ Lorentzian Matrices (Version 1.0.2)

## 1. Deterministic PDF Build

- **PDF file:** `main.pdf` (10 pages, A4, 147021 bytes)
- **PDF SHA-256:** `969930e7ec856a38b3e93e73f016c4077cace5fd3481d523abaf23db610eb2da`
- **Compiler:** `pdflatex` (`pdfTeX 3.141592653-2.6-1.40.24`, TeX Live 2022/Debian, 3 passes x 2 independent clean builds)
- **Environment:** `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`
- **Warnings / Overfulls / Undefined Refs:** 0
- **Byte-identical across independent builds:** YES

## 2. Exact Rational Verifier (`scripts/verify_spsq_dcut.py`)

- **Verifier SHA-256:** `043320c20d8e109cca43e8e076b704c713c315bb9796a6385199177a6c4d2586`
- **Command 1:** `python3 -I -S -B -W error scripts/verify_spsq_dcut.py` -> exit 0, stderr 0 bytes
- **Command 2:** `python3 -I -S -B -O -W error scripts/verify_spsq_dcut.py` -> exit 0, stderr 0 bytes
- **Dual-mode stdout byte-identical:** YES
- **Negative control (`--negative`):** exit 2
- **Unknown flag guard (`--bogus`):** exit 2

## 3. Verifier Output

```text
[CHECK 1] 2<=p<=q<=12: 34 coprime pairs (0 symmetric balanced cuts), 32 non-coprime pairs (unscaled uniform cut exact)
[CHECK 2] Bezout Selection Lemma + exact 5-orbit boundary identity + mu==2*lam iff q==p+1 (37 cases) verified for all 431 coprime pairs 3<=p<q<=40
[CHECK 3] M_{3,4}: Bezout (d=1, u=1, eps=+1), cuts=(0,1,1) & (0,1,1), ceil_iner=(1, 5, 1), int_iner=(1, 6, 0) OK
[CHECK 3] M_{3,5}: Bezout (d=1, u=2, eps=-1), cuts=(0,1,2) & (0,2,4), ceil_iner=(1, 6, 1), int_iner=(1, 7, 0) OK
[CHECK 3] M_{4,5}: Bezout (d=1, u=1, eps=+1), cuts=(0,1,1) & (0,1,1), ceil_iner=(1, 7, 1), int_iner=(1, 8, 0) OK
[CHECK 3] M_{5,7}: Bezout (d=2, u=3, eps=-1), cuts=(0,2,3) & (0,4,6), ceil_iner=(1, 10, 1), int_iner=(1, 11, 0) OK
[CHECK 3] M_{5,8}: Bezout (d=2, u=3, eps=+1), cuts=(0,2,3) & (0,2,3), ceil_iner=(1, 11, 1), int_iner=(1, 12, 0) OK
[CHECK 3b] M_{3,4}(4/3, 3/2, 1): Met_7 OK, 7-pt hypermetric excess=1 (>0, not in CUT_7), exact 8-cut DCUT_7 decomposition OK, inertia=(1, 5, 1)
[CHECK 4] p=2 single-orbit identity (q=3..9, 35 (q,t) pairs) and interior shift (t=ceil(q/3)) OK
[CHECK 5] Closed-form quadratic Delta_a formula verified identically across 48 exact rational cases
ALL CHECKS PASSED
```

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25879683
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file main.pdf was typeset again with its DOI: 147021 bytes, SHA-256 969930e7ec856a38b3e93e73f016c4077cace5fd3481d523abaf23db610eb2da. SHA256SUMS lists the deposited bytes.
