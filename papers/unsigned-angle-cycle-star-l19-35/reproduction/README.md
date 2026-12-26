# Reproduction archive

Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326

The angle examples and the Lean steps use only the standard libraries. The L19 global search and adversarial replay need Python packages NumPy and SciPy. The tree-set census and T35 global search can each take several minutes.

From the extracted archive root, begin with `shasum -a 256 -c SHA256SUMS`.

## Replays

C1 verification/V03_JING_CYCLE_STAR_OBSTRUCTION_20261209/verify_v03_cycle_star_and_k23.py

~~~sh
python3 -I -B verification/V03_JING_CYCLE_STAR_OBSTRUCTION_20261209/verify_v03_cycle_star_and_k23.py
~~~

C2 verification/V03_JING_CYCLE_STAR_OBSTRUCTION_20261209/JingV03CycleStarTheorem.lean

~~~sh
lean -DwarningAsError=true verification/V03_JING_CYCLE_STAR_OBSTRUCTION_20261209/JingV03CycleStarTheorem.lean
~~~

C3 verification/V03_JING_K4E_OBSTRUCTION_20261209/verify_v03_k4e_open_neighborhood.py

~~~sh
python3 -I -B verification/V03_JING_K4E_OBSTRUCTION_20261209/verify_v03_k4e_open_neighborhood.py
~~~

C3 verification/JingV03K4eNeed5.lean

~~~sh
lean -DwarningAsError=true verification/JingV03K4eNeed5.lean
~~~

C7 verification/independent_recheck_l19/l19_recheck.py

~~~sh
python3 -I -B verification/independent_recheck_l19/l19_recheck.py verification inputs/l19_witness.json verification/H76_W37v03_GORDAN_L19/out_h76_greedy_best.json adv36
~~~

C8 verification/independent_recheck_l19/l19_recheck.py

~~~sh
python3 -I -B verification/independent_recheck_l19/l19_recheck.py verification inputs/l19_witness.json verification/H76_W37v03_GORDAN_L19/out_h76_greedy_best.json replay verification/independent_recheck_l19/l19_T35_deletion_witnesses.json
~~~

## Extended replays

C5 verification/H74_W37_UNSIGNED_ANGLE_EXACT/h74_k4e.py

~~~sh
D="$PWD/verification/H74_W37_UNSIGNED_ANGLE_EXACT"; cd "$(mktemp -d)" && python3 -I -B -c "import sys,runpy; d=sys.argv[1]; sys.path.insert(0,d); sys.argv=['h74_k4e.py', '1000']; runpy.run_path(d+'/h74_k4e.py', run_name='__main__')" "$D"
~~~

C6 verification/H74_W37_UNSIGNED_ANGLE_EXACT/h74_laman.py

~~~sh
D="$PWD/verification/H74_W37_UNSIGNED_ANGLE_EXACT"; cd "$(mktemp -d)" && python3 -I -B -c "import sys,runpy; d=sys.argv[1]; sys.path.insert(0,d); sys.argv=['h74_laman.py']; runpy.run_path(d+'/h74_laman.py', run_name='__main__')" "$D"
~~~

C6 verification/H74_W37_UNSIGNED_ANGLE_EXACT/h74_g10.py

~~~sh
D="$PWD/verification/H74_W37_UNSIGNED_ANGLE_EXACT"; cd "$(mktemp -d)" && python3 -I -B -c "import sys,runpy; d=sys.argv[1]; sys.path.insert(0,d); sys.argv=['h74_g10.py']; runpy.run_path(d+'/h74_g10.py', run_name='__main__')" "$D"
~~~

C6 verification/tree_set_exhaustive_count_20261209/count_tree_sets.py

~~~sh
V=verification/tree_set_exhaustive_count_20261209; python3 -I -B "$V/count_tree_sets.py"
~~~

C8 verification/independent_recheck_l19/l19_recheck.py

~~~sh
python3 -I -B verification/independent_recheck_l19/l19_recheck.py verification inputs/l19_witness.json verification/H76_W37v03_GORDAN_L19/out_h76_greedy_best.json t35
~~~
