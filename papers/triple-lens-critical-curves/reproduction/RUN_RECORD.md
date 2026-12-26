# Verification for 1.0.2 · 15 December 2026

Lean 4.35.0 ran with warnings treated as errors. The six axiom reports are for the finite statements in the Lean file. The Python checks gave identical output with and without optimization. SHA256SUMS lists every file except itself.

### check_tree_catalog.py

    TRIPLE_LENS_CATALOG_PASS tags=24 poles=3 finite_zeros=4

### verify_triple_lens.py

    ASTRA TRIPLE LENS VERIFIED (-O IMMUNE): benchmarks=4/4 ref_witnesses=14/14 conquest_1_0p1_0p01=9/9 phase_witnesses=4/4 counterexamples=3/3

### verify_triple_lens_v2.py

    ASTRA TRIPLE LENS VERIFIED (-O IMMUNE): benchmarks=4/4 ref_witnesses=14/14 conquest_1_0p1_0p01=9/9 phase_witnesses=4/4 counterexamples=3/3

### verify_triple_lens_v3.py

    ASTRA TRIPLE LENS V3 VERIFIED (-O IMMUNE): catalog=24(max_depth=4,11+13) benchmarks=4/4 ref_witnesses=14/14 conquest_1_0p1_0p01=9/9 phase_witnesses=4/4 exact_rational_regions=111 counterexamples=4/4

