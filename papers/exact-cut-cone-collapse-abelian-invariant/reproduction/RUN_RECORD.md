# Build & Exact Rational Verification Record

- **Manuscript:** `abelian_zonoid_cut_1.0.1.pdf`
- **Compiler:** `pdflatex` (deterministic 3-pass build, `SOURCE_DATE_EPOCH=1700000000`, `FORCE_SOURCE_DATE=1`)
- **Determinism:** Byte-identical across two independent clean builds (`PDF_BYTE_IDENTICAL=YES`, 0 LaTeX warnings/overfulls)
- **Pages:** `10`
- **Byte size:** `511406`
- **PDF SHA-256:** `10714398cc20922be208dd637dca39c1cfc53e2caf23520a6601df3f163409ca`
- **Verifier:** `verify_abelian_zonoid_cut.py`
- **Modes tested:**
  - `python3 -I -S -B -W error verify_abelian_zonoid_cut.py` (exit `0`, 0-byte stderr)
  - `python3 -I -S -B -O -W error verify_abelian_zonoid_cut.py` (exit `0`, 0-byte stderr, byte-identical stdout)
  - `python3 -I -S -B -W error verify_abelian_zonoid_cut.py --negative` (exit `2`, detects 5-gonal hypermetric violation of `M_7`)
  - `python3 -I -S -B -W error verify_abelian_zonoid_cut.py --bogus` (exit `2`, rejects unrecognized CLI flag)

## Verifier Output

```text
=== CHECK 1: Universal l1-Conjugation Identity & Cut-Cone Membership ===
  Z_4 (n=4): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; cut_support=7, total_weight=240
  Z_5 (n=5): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; cut_support=15, total_weight=440
  Z_6 (n=6): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; cut_support=30, total_weight=372
  Z_7 (n=7): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; cut_support=63, total_weight=672
  Z_2^2 (n=4): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; cut_support=7, total_weight=292
  Z_2^3 (n=8): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; cut_support=92, total_weight=888
  Z_2xZ_3 (n=6): ||Phi(g)-Phi(h)||_1 == F_{h-g}(u,v) EXACT; cut_support=24, total_weight=468
=== CHECK 2: Self-Pairing Defect, Pullback Pi_a & Even-n Cross-Term ===
  n=4 (even): 2F_1-F_2 = 701/72 >= 701/72 > 0; cross(1,1_alt) = 64 == 4n^2
  n=5 (odd):  2F_1-F_2 = 1397/72 >= 1373/72 > 0
  n=6 (even): 2F_1-F_2 = 38195/1176 >= 12601/392 > 0; cross(1,1_alt) = 144 == 4n^2
  n=7 (odd):  2F_1-F_2 = 698713/14112 >= 76913/1568 > 0
  n=8 (even): 2F_1-F_2 = 9011893/127008 >= 8870269/127008 > 0; cross(1,1_alt) = 256 == 4n^2
  Pullback Pi_a identity verified for all generators a in (Z/5Z)^x and (Z/7Z)^x.
=== CHECK 3: Exact G-Equivariant Cut-Lift Convergence & K(C) Bound ===
  C_5(2) lift L=  1: P_01=20, P_02=32, ratio=8/5
  C_5(2) lift L= 10: P_01=92, P_02=176, ratio=44/23
  C_5(2) lift L=100: P_01=812, P_02=1616, ratio=404/203
  Z_2^2 full-dim lift (L=10000, eps=1/10000): norm=(200040001/4000000000000, 4000600040001/4000000000000, 4000600040001/4000000000000)
  Z_2^2 explicit error bound K(delta({0,1})) = 113/8 verified at L=10000.
=== CHECK 4: Sharp Separation Witnesses ===
  C_5(5/2): row_sum=7, tri_excess=1/2, LDL^T_pivots=['2', '15/8', '7/15', '5/28']
  M_7(5,2,3): row_sum=20, 5-gonal_excess=2, LDL^T_pivots=['10', '18/5', '2', '3/2', '17/54', '7/34']
  M_7'(10,5,6): row_sum=42, 5-gonal_excess=2, LDL^T_pivots=['20', '35/4', '28/5', '21/5', '7/3', '7/4']
  3D Z_2-inv two-orbit zonotope: P_01=80, P_02=480, tri_excess=320 > 0
  7D (S_3xS_4)-inv 26-gen zonotope: A-A=249961/25, B-B=501521/25, A-B=271941/25, 7-gonal_excess=991434/25 > 0 (in int(MET_7) \ HYP_7)
ALL CHECKS PASSED (ZERO FLOATS, EXACT RATIONAL ARITHMETIC).
```

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25634920
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
