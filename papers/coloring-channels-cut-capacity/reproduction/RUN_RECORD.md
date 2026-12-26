# Run Record

## Environment & Commands Executed (v1.0.1)

- **Python verifier** (`verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py`):
  - `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error` (0-byte diff, 0 stderr bytes, exit status 0):
    ```text
    SUITE_A A1_q1e6_k4 r_c1=6 r_bb=8 C1_LT=103000 BBBC_GT=105400 CUT_LT=109000 GUB_GT=109000
    SUITE_A A2_q1e6_k6 r_c1=10 r_bb=18 C1_LT=109000 BBBC_GT=114200 CUT_LT=119800 GUB_GT=119800
    SUITE_A A3_q1e7_k4 r_c1=15 r_bb=20 C1_LT=910000 BBBC_GT=930400 CUT_LT=955000 GUB_GT=955000
    SUITE_A A4_q1e7_k6 r_c1=25 r_bb=45 C1_LT=955000 BBBC_GT=999100 CUT_LT=1035000 GUB_GT=1035000
    SUITE_A A5_q1e8_k4 r_c1=30 r_bb=40 C1_LT=8050000 BBBC_GT=8177800 CUT_LT=8350000 GUB_GT=8350000
    SUITE_A A6_q1e8_k6 r_c1=50 r_bb=90 C1_LT=8350000 BBBC_GT=8700000 CUT_LT=8950000 GUB_GT=8950000
    SUITE_B PROT_q20_k5_t12 CORE1_LT=12 BBBC_KR_GT=12 EXACT_G_BRACKET=13_14
    SUITE_C K_SWEEP_3_20 COUNT=18 ALL_OK=1
    SUMMARY A=6 B=1 C=18
    TOTAL_FNV1A_64=2914d029e448abea
    ```
  - Negative control (`--negative`): `NEGATIVE_CONTROL NEG1=1 NEG2=1 NEG3=1` (exit status 1). Note: NEG3 checks the complete-bipartite proxy $K_{2,18}$, not the explicit core-one family; the explicit core-one family counterexample ($q=20, k=5, t=12$, blocks $[2..5],[6..9],[10..13],[14..17],[16..19]$) is certified separately by exact rational arithmetic: $\mu_G(1/12) = -13/3888 < 0 < 14330/371293 = \mu_G(1/13)$.
- **ISO C99 verifier** (`verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.c`):
  - Compiled with `gcc -std=c99 -O3 -Wall -Wextra -Werror`; exit status 0, bit-exact match `TOTAL_FNV1A_64=2914d029e448abea`.
- **Independent building-block check** (`verification/ip.py`):
  - `formula mismatches: 0 | qcap K_{r,q-r} q=20: [9.109589, 10.858942, 12.041142, 12.918103, 13.586983, 14.095779, 14.471584, 14.73063, 14.882612, 14.932726]`
- **Lean 4 formalization** (`formal/YuGeSchwartz261229650ColoringChannelsCutCapacity.lean`):
  - Formalizes the cut inequality, constant hierarchy, Bernoulli criterion, and $q=20$ polynomial inequalities only (not Suite A or the asymptotics). Included as shipped with header/comment fixes (not re-executed in this build environment).
- **LaTeX build**: 3-pass `pdflatex` on `paper/main.tex` (8 pages, zero errors, zero warnings, zero Overfull/Underfull boxes).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25628659
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
