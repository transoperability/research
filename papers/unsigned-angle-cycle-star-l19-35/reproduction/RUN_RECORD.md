# Run record — version 1.0.0, 9 December 2026

Fresh unpack of `unsigned-angle-cycle-star-l19-35-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 83/83 OK; the file set equals the list |
| C1 verification/V03_JING_CYCLE_STAR_OBSTRUCTION_20261209/verify_v03_cycle_star_and_k23.py | PASS | 4.5 s | V03_CYCLE_STAR_PASS k23_6sets_gar=0/1728(all_5005_fail) k24_cand8_gar=0/17424 cycle_star=21/21(k=2..8) posctrl_opp6=1/1  |
| C2 verification/V03_JING_CYCLE_STAR_OBSTRUCTION_20261209/JingV03CycleStarTheorem.lean | PASS | 4.1 s | 'JingV03CycleStarTheorem.same_halfplane_ray_lock' depends on axioms: [propext, Quot.sound] |
| C3 verification/V03_JING_K4E_OBSTRUCTION_20261209/verify_v03_k4e_open_neighborhood.py | PASS | 4.2 s | V03_K4E_OBSTRUCTION_PASS p0_70=(25_disconn,45_not_gar) negctrl_5angle=GAR open_ball=100/100 posctrl_opp=20/20 |
| C3 verification/JingV03K4eNeed5.lean | PASS | 5.5 s | 'JingV03K4eNeed5.k4e_witness_all70_fail' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C7 verification/independent_recheck_l19/l19_recheck.py | PASS | 7.6 s | ADV36 size 36 rank 34 verdict NOT_GAR witness_ok True |
| C8 verification/independent_recheck_l19/l19_recheck.py | PASS | 1.5 s | L19_T35_MINIMAL deletions 35 rank_lt_34 30 not_gar_witness_ok 5 minimal True |
| tectonic main.tex | PASS |  | 0 warnings, 15 pages |
