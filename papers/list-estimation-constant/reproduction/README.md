# list-estimation-constant-1.0.0

Supporting code and manuscript for:
**The One-Dimensional List-Estimation Constant: Unique Optimal Quantizers, Certified Values, and the Limit 9/4**

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
ORCID: https://orcid.org/0009-0007-6512-3326

## Contents

- `paper/main.tex` — LaTeX source of the manuscript (Version 1.0.0).
- `paper/main.pdf` — compiled manuscript PDF (Version 1.0.0).
- `check_independent_listest2.py` — independent verifier of record (integer interval arithmetic shooting enclosures for `k = 2..12`, structure checks, outer-cell Hankel identities, uniform lower bounds, and numerical diagnostics; `SUMMARY pass=24 total=24`). Lines marked `[CERT]` are rigorous; lines marked `[NUM]` are floating-point experiments.
- `check_independent_listest2.out` — reference output recorded for `check_independent_listest2.py`.
- `verify_list_estimation_constants.py` / `verify_list_estimation_constants.c` — second computation (confluent hypergeometric enclosure of `lambda_2`, Poincaré–Miranda box for `(lambda_3, h_3)`, and algebraic gates; `60/60`, `FNV1A_64=0873d46bc50e3055`). Note that the Python and C99 programs share one algorithm, so their agreement verifies the port rather than serving as independent evidence.
- `list_estimation_constants.lean` — Lean 4 arithmetic and polynomial identity checks (16 theorems, no Mathlib). Carried forward verbatim without re-execution because the `lean` binary is absent on the build host.
- `RUN_RECORD.md` — commands and verification outputs recorded during packaging.
- `SHA256SUMS` — SHA-256 checksums for all files in this archive.

## Replay

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error check_independent_listest2.py
python3 -I -B verify_list_estimation_constants.py
python3 -I -B -O verify_list_estimation_constants.py
cc -O2 -std=c99 -Wall -Wextra -Werror -o /tmp/vlec_c verify_list_estimation_constants.c -lm && /tmp/vlec_c
```

## Status

Version 1.0.0 (2026-12-25) — Preprint.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626430
