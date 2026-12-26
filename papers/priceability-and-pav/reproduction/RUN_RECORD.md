# Verification for 1.0.4 · 15 December 2026

Lean 4.35.0 checked the auxiliary results with warnings treated as errors. Python gave identical output with and without optimization. SHA256SUMS covers every file except itself.

### verify_k9_threshold_and_sec6.py

    VERIFIED_K9_THRESHOLD_AND_SEC6_PASS checks=7 fails=0 k9_window=1498<1512<=1515 k9_rem=19/21 sec6_disjoint_xy=1 sec6_q_lb=1/6 sec6_q_ub=1/8 sec6_combs=190 sec6_gap=1/88

### verify_priceable_max_pav_20261203.py

    VERIFIED_PRICEABLE_MAX_PAV checks=43 fails=0 k9_n227_gap=1/1362 k9_sup=101/227 k8_farkas=35/35
