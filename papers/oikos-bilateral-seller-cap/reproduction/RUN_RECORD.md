# Release verification

Both Python scripts were tested in ordinary and optimized mode. Their outputs matched. The arithmetic module compiled with Lean 4.35.0 and warnings treated as errors. Its scope is specified in the paper. The archive manifest covers every file except itself.

## verify_gap_structure_and_small_example.py

    GAP_STRUCTURE_PASS ex_2x2_r1=14/17 ex_2x2_r3=15/17 ex_2x2_rgap=1 gaps=41 bps=860 pos_bps=820 zero_bps=40 mids=901 probes=1761 max_cap=20893939/399886900 below_0793291=True

## verify_seller_cap_20261203.py

    SELLER_CAP_GAPS probes=1761 cap=20893939/399886900 ratio=93881033534348969749735836100577119019178880607167878790646425269008629756617223344745/118343883762234279760578091722402730587680942020540121916445752541621563092494061787152 below_0793291=True
    VERIFIED_SELLER_CAP checks=14 fails=0 n40_ub_num=5809688766267343353160151028273993428444738085130176571930612865468313652985434875000 n40_ub_den=7396492735139642485036130732650170661730058876283757619777859533851347693280878861697 below_07855=True below_rho_star=True
