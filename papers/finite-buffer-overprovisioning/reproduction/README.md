# Finite-Buffer Overprovisioning in Strategic Queuing with No-Regret Learners

Version: 1.0.0
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326, B2AGI · TRANSOPERABILITY)
Sites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `main.pdf` — Compiled 6-page manuscript (Letter paper)
- `main.tex` — LaTeX source
- `CITATION.cff` — Citation metadata (placeholder DOI `10.5281/zenodo.25617475`, `CC-BY-4.0`)
- `CHANGELOG.md` — Version history
- `SHA256SUMS` — SHA-256 checksums for all files in this package
- `src/verify_tardos_2610_19179_finite_buffer.py` — Pure-integer Python verifier (dual-mode `-I -B` / `-I -B -O`)
- `src/verify_tardos_2610_19179_finite_buffer.c` — Pure-integer ISO C99 verifier
- `src/check_independent_finite_buffer.py` — Independent exact Fraction checker (1054 checks, 3 mutations)
- `src/tardos_2610_19179_finite_buffer_proof.lean` — Bundled Lean 4 source (arithmetic shells `thm01`–`thm04`, birth–death algebra `thm05`–`thm08`, rational-root assumption `thm10a`, inequality `thm10b`; Lean CLI not executed in this environment)

## Reproducing Checks
```bash
sha256sum -c SHA256SUMS
python3 -I -B src/verify_tardos_2610_19179_finite_buffer.py
python3 -I -B -O src/verify_tardos_2610_19179_finite_buffer.py
python3 -I -B src/check_independent_finite_buffer.py
gcc -std=c99 -O2 -Wall -Wextra -Werror src/verify_tardos_2610_19179_finite_buffer.c -o /tmp/verify_lm67 && /tmp/verify_lm67
```

Expected digest line (Python and C99 identical):
`PASS TARDOS_2610_19179_FINITE_BUFFER MARKOV=80 SANDWICH=25 SEP=16 MULTI=18 BERN=81 TOTAL=220 FNV1A_64=14c8178d91ce82b7`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617475
