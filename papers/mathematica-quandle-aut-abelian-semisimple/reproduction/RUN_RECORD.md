# Run record — version 1.0.3, 16 December 2026

Fresh unpack of `mathematica-quandle-aut-abelian-semisimple-1.0.3.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS |  | 19/19 OK (all archive files except `SHA256SUMS` itself, including `RUN_RECORD.md`); the file set equals the list |
| Subdirectory SHA256SUMS (`verification/algebra`, `verification/finite`) | PASS |  | 2/2 OK and 8/8 OK |
| Finite quandle counts (`-I -B` & `-I -B -O`) | PASS | < 1 s | V11_QUANDLE_ABELIAN_SEMISIMPLE_PASS abelian_staircase=10/10 a5x2_stab=3600/28800(swap_hits=0,D2_size=156) a5x3_rigid=1/6 reductive_aut=(V4xA5:240,C4xA5:240) counterexample=3/3 |
| Factor exchanges (`-I -B` & `-I -B -O`) | PASS | < 1 s | V11_ADDENDUM01_PASS total_28800=28800 c12_d2=(id:3600,swap:0) class_counterexample=(C20:14400,C15:14400) nc2_aut=(disjoint:8,shared:16) support_graph_sym=1/6 counterexample=3/3 |
| Simple-group selectors (`-I -B` & `-I -B -O`) | PASS | ~ 125 s | V12_SIMPLE_SELECTORS_PASS a5_d2_gen=3600 psl27=(168,336,D2=528,stab=28224,swap=0) a6=(360,1440,min_single_stab=720,C=112,stab=360) |
| Infinite `PSL(2,p)` family & `PSL(2,8)` (`-I -B` & `-I -B -O`) | PASS | ~ 32 s | V13_PSL_FAMILY_PASS psl28=(504,1512,9A=56:stab=504,7A=72:stab=504,neg=(1512,1512,1512)) psl2_5=(60,120,C=12,stab=60,neg_pab=120,neg_2a=120) psl2_7=(168,336,C=24,stab=168,neg_pab=336,neg_2a=336) psl2_11=(660,1320,C=60,stab=660,neg_pab=1320,neg_2a=1320) psl2_13=(1092,2184,C=84,stab=1092,neg_pab=2184,neg_2a=2184) |
| Independent finite computation (`-I -B` & `-I -B -O`) | PASS | ~ 1 s | QUANDLE_CROSSCHECK_PASS a5sq_c12=(D=156,stab1=60,id=3600,swap=0) class_counterexample=(c20:120->7200,c15:120->14400) q18_aut=240(cross=0) q17_aut=240(cross=0) |
| Lean kernel (`MilitaruV11QuandleAlgebra.lean`) | NOT RE-RUN IN 1.0.3 BUILD ENV |  | Only header comments updated in 1.0.1 (`n1, n2 >= 1` signature scope); proof terms unchanged from 1.0.0 (`LEAN_RC0_NO_SORRY` in 1.0.0) |
| pdflatex main.tex (3 passes) | PASS |  | 0 warnings, 0 overfulls, 16 pages |

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25614535
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## 1.0.7 (2026-12-25)
- verify_v12_simple_selectors.py (dual-mode python3 -I -B vs -O, 0-byte diff): V12_SIMPLE_SELECTORS_PASS a5_d2_gen=3600 psl27=(168,336,D2=528,stab=28224,swap=0) a6=(360,1440,min_single_stab=720,C=112,stab=360)
- verify_v15_almost_simple_psl2q.py (dual-mode python3 -I -B vs -O, 0-byte diff): ALMOST_SIMPLE_PSL2Q_VERIFIED pgl2_9=(720,90) pgammal2_9=(1440,C=210,normal=1,old_fail=90/90) pgammal2_8=(1512,84) pgl2_25=(15600,650) neg_controls=3
- Prior v1.0.6 token pgammal2_9=1440 checked generation order only, not normality; v1.0.7 adds full conjugation-closure verification.
- Lean 4 CLI is not installed in this environment; MilitaruV11QuandleAlgebra.lean was not re-executed in 1.0.2-1.0.7.

## Release build

- Released version: 1.0.7, https://doi.org/10.5281/zenodo.25618349
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
