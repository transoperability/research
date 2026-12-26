# Verification Run Record

- **Paper:** Total Two-Dimensional Asynchronous Certification and Parallel Diameter Compression in the Magic Photo Cube
- **Version:** `1.0.1` (17 December 2026)
- **Concept DOI:** `10.5281/zenodo.25289219`
- **Python Environment:** Python 3.11.2 (pure standard library only: `ast`, `collections`, `fractions`, `itertools`, `math`, `sys`)

## Commands Executed

```bash
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

- **Dual-mode output difference:** `0` bytes

## Gate Results (10/10 PASS)

```text
[PASS] AST_SELF_AUDIT :: violations=[]
[PASS] POSCTRL_1_graph_and_tuple_counts :: poses=24 par=672/32 nonpar=1356/124
[PASS] POSCTRL_2_2D_bivariate_bernstein_twoline_32 :: biv_2d_pass=32/32 (depth=0)
[PASS] POSCTRL_3_all_156_passing_counter_both_sequential :: par=32/32 nonpar=124/124
[PASS] POSCTRL_4_diameter_compression_8_to_5 :: single(E=64,d=8) sc(E=96,d=6) st(E=96,d=8) all(E=128,d=5)
[PASS] NEGATIVE_CONTROL_1_all_156_colliding_fail_sequential :: 156/156
[PASS] NEGATIVE_CONTROL_2_barrier_point_collides_h_1_1000
[PASS] NEGATIVE_CONTROL_3_zero_nonparallel_twoline_moves
[PASS] SHARPNESS_1_8x8_grid_false_rescue_32 :: 32/32
[PASS] SHARPNESS_2_single_spans_all_24_yet_parallel_cuts_diameter :: diam_drop=8->5 hist_s={0: 24, 1: 64, 2: 84, 3: 80, 4: 68, 5: 64, 6: 68, 7: 80, 8: 44} hist_all={0: 24, 1: 128, 2: 136, 3: 128, 4: 140, 5: 20}
MAGIC_H4_OVERALL=PASS biv2d=32/32 seq_counter=32/124 diam=(8,6,8,5) edges=(64,96,96,128) failures=0
```

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25400448
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
