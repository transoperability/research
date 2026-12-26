# evenmap — even-sum remark (paper §4, Remark 6)

`evenmap.c` enumerates all question sets of size m on K_a □ K_b □ K_c (first question fixed to (0,0,0) by vertex transitivity) and records, per shape class, the least number of colliding pairs of secrets.

    cc -O2 -o ./evenmap-check evenmap/evenmap.c
    ./evenmap-check 4 4 4 5 1 0 > map_4_4_4_m5_s1o0.json

The last two arguments are a stride and an offset. For (5,5,6) run `./evenmap-check 5 5 6 7 4 OFFSET` for OFFSET = 0, 1, 2, 3 (one run with stride 1 would exceed the 32-bit counter in the source); the four outputs are `map_5_5_6_m7_s4o0.json` … `s4o3.json`.

Outputs used in the paper (minimum over all classes): (4,4,4) m=5 → 1 · (4,4,6) m=6 → 1 · (4,5,5) m=6 → 2 · (5,5,6) m=7 → 1 (four strides `s4o0`–`s4o3`, combined in `map_5_5_6_m7_combined.json`). This is a computed observation reported as a remark, not a theorem of the paper.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141038
