# Release verification

Both Python scripts were tested in ordinary and optimized mode. Their outputs matched. The arithmetic module compiled with Lean 4.35.0 and warnings treated as errors. Its scope is specified in the paper. The archive manifest covers every file except itself.

## verify_3cost_20261204.py

    SUMMARY: leaves=2484 uncert=0 extremal_ok=True PASS

## verify_independence_and_below_1_20.py

    BELOW_ONE_TWENTY_PASS strips_ok=2 leaves_1_25=78 leaves_1_100=435 uncert_1_1000=19 zero_div_at_0=True grid_points=2527 grid_counterexamples=0 max_point_excess=-5580291/76783700
