# Run record — version 1.0.2, 14 December 2026

Fresh unpack verification of `vita-async-bn-symmetry-1.0.2.zip` into an empty directory on Linux x86_64 with CPython 3.11.2 and pdfTeX.

| Step | Result | Details |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 17/17 OK; archive file set equals manifest |
| `python3 -I -B verification/verify_all_n_and_k1.py` | PASS | `ALL_N_AND_K1_PASS` (340 OR-recovery pairs `N=1..4`, `K=1` OGF `n=0..15`, `B_n`-generator BFS `n=1..4` 10,552 maps, AST `floats=0, asserts=0, divs=0`, 0 diff vs `-I -B -O`) |
| `python3 -I -B verification/verify_burnside_and_tscc.py` | PASS | `BURNSIDE_AND_TSCC_PASS` (27 Burnside entries `N=1..6`, `N=1,2` brute-force cross-check, `N=2` TSCC `67/16/63/12` & witness `[3,0,0,0]`, 0 diff vs `-I -B -O`) |
| `python3 -I -B verification/verify_single_law_proof.py` | PASS | `SINGLE_LAW_PROOF_PASS` (`exact_p=48 flt64_p=48 exact_p2=48 flt64_p2=48 joint=48`, 0 diff vs `-I -B -O`) |
| `python3 -I -B verification/verify_async_bn_sym.py` | PASS | `VITA_ASYNC_BN_SYMMETRY_PASS n2_all16=ok n3_rep=1152->16 n3_segre=48` (0 diff vs `-I -B -O`) |
| `python3 -I -B verification/replay_signed_census_20261201.py` | PASS | `VITA_SIGNED_CENSUS_PASS: CPython 3.11.2` (0 diff vs `-I -B -O`) |
| `pdflatex main.tex` (x2) | PASS | 0 warnings, 0 overfulls, 26 pages; Page 1 fits Title + Author + Abstract + Keywords completely; byte-identical to standalone PDF |
| Lean 4.35.0 (`verification/AsyncBNSymmetryCensus.lean`) | NOT RE-RUN | Lean not installed in this environment; v1.0.1 source and axiom log preserved verbatim |
