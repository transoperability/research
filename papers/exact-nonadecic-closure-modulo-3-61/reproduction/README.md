# Exact Nonadecic Closure Modulo 3^61 (Reproduction Package, 1.0.1)

Reproduction archive for:

> **Exact Nonadecic Closure Modulo $3^{61}$: Complete Modulo-$27$ Support and Third-Layer Equipartition Breaking**

- Concept DOI: `10.5281/zenodo.25539532`
- Prior release (1.0.0) DOI: `10.5281/zenodo.25539533`

## Contents

- `paper/main.tex` — LaTeX source (5 pages, compiles cleanly with `pdflatex`)
- `paper/main.pdf` — compiled manuscript PDF
- `paper/fig1_nonadecic_3p61.pdf` — vector figure
- `paper/generate_fig.py` — figure regeneration script
- `verification/verify_mod127173474825648610542883299603_nonadecic.py` — exact-integer/rational verifier (`75/75 PASS`)
- `RUN_RECORD.md` — verification log and hashes
- `CHANGELOG.md` — version history
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — checksums of all other files in this archive

## Running the Verifier

```bash
python3 -I -B verification/verify_mod127173474825648610542883299603_nonadecic.py
python3 -I -B -O verification/verify_mod127173474825648610542883299603_nonadecic.py
```

Both modes produce identical output (`passed=75 failed=0`, SHA-256 `3fdf2b283436d2a85d92532ca120089f8d1f5a7d2ddf3ea7232816dd9106b996`). Expect roughly 1 minute wall time (dominated by the `B = 3^13` loop of `1,062,882` modular inversions; batch inversion would shorten this further).

Single-mutation negative controls (`--mutate 1`, `--mutate 2`, `--mutate 3`) exit with code `1`. Unknown or malformed arguments print usage to `stderr` and exit with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627789
