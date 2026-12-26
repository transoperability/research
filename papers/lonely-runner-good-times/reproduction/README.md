# Good times for integer runners without odd signed relations

The exact replay checks a finite range. For the two all-dimension integer comparisons, open verification/RunnerBounds.lean from a Lean 4.35.0 project with built Mathlib. The analytic bound is proved in the manuscript.

## Replay

Run in the extracted folder.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verification/verify_constants.py
