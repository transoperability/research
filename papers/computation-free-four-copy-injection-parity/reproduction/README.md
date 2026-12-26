# A Computation-Free Four-Copy Injection for Parity-Separated Partitions (Conjecture 10.3, First Part)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
ORCID: 0009-0007-6512-3326
Date: December 26, 2026
Version: 1.0.0

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/parity-four-copy-injection-1.0.0.pdf` — Compiled A4 PDF (6 pages, 305109 bytes, SHA-256 `370d4afdb0b1cb6904af0c906d39c8fbf56bfac702af5703ef23fc8b8bcc9611`; `pdflatex` 3 passes, 0 errors, 0 warnings, 0 overfull hboxes).
- `code/verify_parity_partitions.py` — Pure-integer Python 3 verifier (exact DP to `m = 60`, exhaustive check to `m = 22`; `--negative 1|2|3|4` exit with code 1).
- `code/verify_parity_partitions_c99.c` — ISO C99 companion (byte-identical stdout to Python; `--negative 1|2|3|4` exit with code 1).
- `lean/parity_four_copy.lean` — Core Lean 4.35.0 file proving weight preservation, length >= 2, explicit left inverse, and injectivity on the list representation of valid triples (plus kernel DP checks for `m <= 14`). Does not formalize the bijection with partitions, the sortedness lemma, the general counting inequality, or Remark 10.4. Uses axioms `propext`, `Quot.sound`, and `Classical.choice` (for five theorems). Not re-compiled in this build environment (Lean 4 CLI absent).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -B code/verify_parity_partitions.py
python3 -I -B -O code/verify_parity_partitions.py
gcc -std=c99 -O3 -Wall -Wextra -Werror code/verify_parity_partitions_c99.c -o verify_c && ./verify_c
```

Expected digest: `VERIFICATION=PASS`, `FNV1A_64=c146a0c7932d1231`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25645726
