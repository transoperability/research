# Four-factor metric dimension — version 1.0.4 (15 December 2026)

Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea

Read [the paper](paper/main.pdf). The score of a question is the number of positions agreeing with the secret. In the static game the answer vector must be injective on the legal board. The quantity in the note is the number of questions in that fixed list.

With Python 3.11+ without `-O`, Lean 4.35.0 and a C compiler, run:

```sh
python3 -I -B verify.py quick
python3 -I -B code/verify_v104_audit.py
python3 -I -B -O code/verify_v104_audit.py
python3 -B verify.py lean
python3 -B verify.py drat --cert-dir /path/to/retained-proof-files --case 3_3_4_7_m5
```

| Claim | Exact object and replay |
| --- | --- |
| 114 resolving lists | `data/four_factor_witnesses.json`, `verify.py quick`, and `lean/FourFactorWitnesses.lean`. The checks enumerate legal words from their dimensions, verify that the queries are legal and compare full answer vectors. Lean verifies uniqueness of packed answers by kernel reduction. |
| (f(3,3,4,5)=6) | Theorem in Section 4, its printed case table and `code/verify_3345.py`. The checker enumerates the projection shapes and surviving colourings, then finds a colliding pair at distance at most three in every joint case. It is run as part of `quick`. The six-query witness is in the table. The separate column-pattern enumeration in `code/verify_3345_columns.cpp` checks the same lower bound directly on full answer vectors. |
| (39/67/8) partition | The 114 four-factor values and 97 three-factor entries. `verify.py quick` derives the maximum triple value of each row and recomputes the counts. The three-factor records identify the prior source in `source`. The `basis` field records the earlier local classification or computation. |
| One-question-smaller lower bounds | `drat/retained.json` pins the 12 retained original CNF/DRAT pairs and their sizes. `verify.py drat` handles one pair at a time. Two archived log sets cover the other 102 main cells, whose proof bytes were released after checking. The mathematical encoding argument and the on-demand regeneration procedure are separate. |

The quick check also verifies seven 3-separating lists at size $f-1$ and nine-question resolving lists in three open cells. The 30 Appendix C witnesses and their historical acceptance records are in `data/appendix_c_replays.jsonl`. The `quick` command checks the witnesses, and `regen --case` compares a regenerated CNF to a recorded digest. Use `python3 -B verify.py remark8` for the separate (4,4,5,7) 3-separation exhaustion.

The case ((3,5,5,8)) belongs to the second regime because the sub-product ((5,5,8)) has dimension nine, as computed in Gledel–Jäger, Section 9. Bailey's Tables 8 and 11 already give the values for (K_3^4) and (K_4^4). [Gledel–Jäger](https://arxiv.org/html/2408.17229v1#S9) · [Bailey](https://ajc.maths.uq.edu.au/pdf/62/ajc_v62_p018.pdf)

For the archived-log cases, read [the regeneration guide](drat/REGENERATE.md). `verify.py hash` checks only the bytes inside the ZIP. Some larger cells outside the main table still have an 8–9 gap (see the paper's open problems section).

`verify.py` runs `quick` by default with no arguments under both `python3 -I -B` and `python3 -I -B -O` (0-byte diff, zero `subprocess`, zero `assert`). Standalone code modules and their scope:
- `code/verify_v104_audit.py`: dual-mode (`-I -B` and `-I -B -O`) audit of the 39/67/8 regime partition vs. 106/1/7 lower-bound provenance, 12 retained CNF/DRAT pairs vs. 102 archived logs, and (3,3,4,5) 5-question 3-peg projections vs. 6-question full witness.
- `code/verify_3345.py`: exhaustive shape/partition/seam check for `f(3,3,4,5) = 6` (also invoked by `verify.py quick`).
- `code/verify_4457_shapes.py` and `code/verify_4457_gluing.py`: shape enumeration and gluing check for `(4,4,5,7)` 3-separation exhaustion (invoked by `verify.py remark8`; distinct from full-resolution DRAT).
- `code/encoder.py`: CNF encoder for `f(a,b,c,d) <= k` (invoked by `verify.py regen --case ...` to match recorded CNF SHA-256 digests).
- `code/verify_3336.cpp` and `code/verify_3345_columns.cpp`: standalone C++17 exhaustive checks for `f(3,3,3,6) >= 6` and `f(3,3,4,5) >= 6`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25262066
