# The Third Tetratriacontic Level Modulo $3^{106}$

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.1 · 24 December 2026
Concept DOI: https://doi.org/10.5281/zenodo.25542715 (previous version 1.0.0: https://doi.org/10.5281/zenodo.25542716)

## Contents
- `paper/main.tex` — LaTeX manuscript (4 pages, A4)
- `paper/main.pdf` — Compiled PDF manuscript (4 pages, A4)
- `paper/generate_fig.py` — Vector figure generator (`pathlib`, no `os` import)
- `paper/fig1_tetratriacontic_3p106.pdf` — 2×2 valuation profile figure
- `verification/verify_mod375710212613636260325580163599137907799836383538729_tetratriacontic.py` — Standalone read-only pure-stdlib exact verifier (`math`, `sys`; zero floats, asserts, eval/exec, or file writes)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod375710212613636260325580163599137907799836383538729_tetratriacontic.py
python3 -I -B -O verification/verify_mod375710212613636260325580163599137907799836383538729_tetratriacontic.py
```
Expected result: `PASSED=99 FAILED=0`, `VERIFY_STATUS=PASS`, zero-byte diff between standard and `-O` runs, stdout SHA-256 `f6a71e402abbb5284f8483346fa0e8fb06488b1ea315b60909f3a7c9458af94f`.
Adversarial mutation checks (`--mutate 1`, `--mutate 2`, `--mutate 3`) exit with status code `1` (`PASSED=98 FAILED=1 | VERIFY_STATUS=FAIL`), and unrecognized CLI arguments exit with status code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25542715

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25611974
