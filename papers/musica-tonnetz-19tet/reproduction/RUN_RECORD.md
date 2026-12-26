# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `musica-tonnetz-19tet-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/check_musica_witness.py | PASS | 0.0 s | MUSICA_WITNESS_OK Class2 preserved=32/36 injective=True |
| C3 verification/check_musica_witness.py | PASS | 0.0 s | MUSICA_WITNESS_OK Class2 preserved=32/36 injective=True |
| C3 verification/check_musica_classes.py | PASS | 3.1 s | MUSICA_CLASSES_OK total=126 classes=3 sizes=[18, 54, 54] |
| tectonic main.tex | PASS |  | 0 warnings, 6 pages |

## Development run for 1.0.2 — 13 December 2026

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| python3 -I -B verification/check_musica_witness.py | PASS | 0.0 s | MUSICA_WITNESS_OK Class2 preserved=32/36 injective=True |
| python3 -I -B verification/check_affine_orbits.py (-B vs -B -O DIFF_EXIT=0) | PASS | 0.1 s | AFFINE_ORBITS_OK total=126 sizes=[18, 54, 54] c6=[6, 3, 3] c8=[4, 4, 0] total_c6=[38, 19, 19] total_c8=[19, 19, 0] |
| python3 -I -B verification/check_class3_optimum.py (-B vs -B -O DIFF_EXIT=0) | PASS | 4.5 s | CLASS3_OPTIMUM_OK prop1_edges=9234 src_c8=39 covers=54 cover_nodes=113855 embed_calls=9852 m_018=29 |

## Version 1.0.2 — 15 December 2026

The four checkers reproduced the witness score, the affine partition, the NetworkX class sizes and the Class 3 exclusion. The optional ten-second solver run found 28, 32 and 29 preserved edges in class order. Those time-limited scores do not replace the archived bounds. The separate anchored pilot returned 32 with five maximizing assignments.
