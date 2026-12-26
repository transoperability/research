# Exact Stability Constants and Conditional Bounds for the Lowest Landau Level Abrikosov Ratio at Prime Levels

Version: 1.0.0
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript and compiled PDF.
- `code/verify_abrikosov_lll_constants.py`: Primary exact-rational Python verifier (16/16 pass, dual-mode).
- `code/verify_abrikosov_lll_constants_second.py`: Second exact-rational Python verifier (16/16 pass, dual-mode).
- `code/check_independent_abrikosov_lll_constants.py`: Independent exact-rational checker (dual-mode).
- `code/verify_abrikosov_lll_replay.c`: Pure-integer C99 independent replay (`gcc -std=c99 -O2 -Wall -Wextra -Werror`, 5/5 pass; `--negative` exits 1).
- `lean/AbrikosovLLLConstants.lean`: Six integer-arithmetic Lean 4 theorems (0 `sorry`). Note: `thm1` is vacuous over `Int` because no integer satisfies $s^2 = 3$ or $s^2 = 7$.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums of all package files.

## Verification Commands
```bash
python3 -I -S -B -W error code/verify_abrikosov_lll_constants.py
python3 -O -W error code/verify_abrikosov_lll_constants.py
python3 -I -S -B -W error code/verify_abrikosov_lll_constants_second.py
python3 -O -W error code/verify_abrikosov_lll_constants_second.py
python3 -I -S -B -W error code/check_independent_abrikosov_lll_constants.py
python3 -O -W error code/check_independent_abrikosov_lll_constants.py
gcc -std=c99 -O2 -Wall -Wextra -Werror code/verify_abrikosov_lll_replay.c -o /tmp/verify_replay
/tmp/verify_replay
/tmp/verify_replay --negative   # expected exit code 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615459
