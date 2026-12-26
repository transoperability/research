# Verification and replay results (v1.0.4, 2026-12-15)

The table gives actual replay results for v1.0.4 in the clean-room environment, alongside baseline steps skipped where external toolchains or companion proof files are absent.

| Step | Mode / Scope | Result | Last line / Summary |
| --- | --- | --- | --- |
| `sha256sum -c SHA256SUMS` | All 50 tracked files | PASS | `50/50 OK` (excluding `SHA256SUMS` itself) |
| `python3 -I -B verify.py quick` | Normal (`__debug__=True`) | PASS | `PASS: prediction window 3/56 (12/114 without scope restriction); sharper rule 13/54 scored` |
| `python3 -I -B -O verify.py` | Full quick check (dual-mode) | PASS | `DIFF=0` vs `python3 -I -B verify.py` |
| `python3 -I -B code/verify_v104_audit.py` | Normal (`__debug__=True`) | PASS | `PASS_V104_AUDIT: regimes=39/67/8 new_lb=7 retained=12(5new+7replay) log_only=102 proj3345=5/5/5_full=6` |
| `python3 -I -B -O code/verify_v104_audit.py` | Optimized (`__debug__=False`) | PASS (`DIFF=0`) | Byte-identical stdout to `-I -B` |
| `python3 -I -B code/verify_3345.py` | Standalone `(3,3,4,5)=6` shape/seam check | PASS | `ALL CHECKS PASSED` (2,760 resolving sets, 41 partitions, 8 seams) |
| `python3 -I -B code/verify_4457_shapes.py` | Standalone `(4,4,5,7)` 3-sep shape filter | PASS | `total resolving (by lemma) 151200`; surviving colourings 240+240 |
| `python3 -I -B code/verify_4457_gluing.py` | Standalone `(4,4,5,7)` 3-sep gluing | PASS | `sets separating all pairs of distance <=3: 0` on both surviving shapes |
| `python3 -I -B verify.py remark8` | Full `(4,4,5,7)` 3-separation exhaustion | PASS | `PASS: (4,4,5,7) has no seven-question 3-separating list` |
| `python3 -I -B verify.py regen --case 4_4_4_5_m6` | `code/encoder.py` CNF regeneration | PASS | `PASS: 4_4_4_5_m6 CNF SHA-256 cd15f11441229c623cf52abe342d519d84608be1fd8541eba7a1369407f27abf` |
| `c++ -O2 -std=c++17 code/verify_3336.cpp` | Exhaustive `f(3,3,3,6) >= 6` | PASS | `531441 normalized five-question lists; resolving=0` |
| `c++ -O2 -std=c++17 code/verify_3345_columns.cpp` | Exhaustive `f(3,3,4,5) >= 6` | PASS | `5 occupied columns: 1679616 lists; 3-separating=0` / `4 occupied columns: 1632960 lists; 3-separating=0` |
| `pdflatex main.tex` (3 passes) | Paper typesetting | PASS | `13 pages`, `0 errors`, `NONZERO_BORDERS=0` |
| `verify.py lean` & `lean bridge` | Lean 4.35.0 kernel replay | SKIPPED | Lean 4.35.0 toolchain not installed in current environment; Lean files unchanged from v1.0.3 |
| Retained DRAT pairs (12) | `drat-trim` proof replay | SKIPPED | Companion CNF/DRAT certificate files are supplied separately (`drat/retained.json`); 102 other cells have archived logs/digests only |
