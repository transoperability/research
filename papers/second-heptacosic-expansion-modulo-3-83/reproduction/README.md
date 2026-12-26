# MOD3990838394187339929534246675572349035227-HEPTACOSIC

Exact second-level heptacosic ($m \le 27 = 3^3$) expansion modulo $3^{83} = 3990838394187339929534246675572349035227$ (shifted precision $h - 3 = 80$).

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled A4 PDF.
- `paper/generate_fig.py`, `paper/fig1_heptacosic_3p83.pdf`: Vector figure script (run from repo root) and output.
- `verification/verify_mod3990838394187339929534246675572349035227_heptacosic.py`: Standalone read-only dual-mode verifier (pure stdlib: `fractions`, `sys`; zero `math`, floats, asserts, `eval`, `exec`, or file writes).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_mod3990838394187339929534246675572349035227_heptacosic.py
python3 -I -B -O verification/verify_mod3990838394187339929534246675572349035227_heptacosic.py
```
Expected: `passed=103 failed=0`, identical output under both modes (`0`-byte diff, ~1.0s wall time).

### Additional CLI flags
- `--skip-b`: Skip the `B = 3^17` sub-block and twin-repunit tower checks (`passed=69 failed=0 SKIPPED_B=1`).
- `--negative`: Run an explicit negative sanity check (`rc=1`, `passed=102 failed=1`).
- `--mutate 1`, `--mutate 2`, `--mutate 3`: Run built-in single-defect mutation tests (`rc=1`, `passed=102 failed=1`).
- Unknown arguments exit with status `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25541656
Prior v1.0.0 archive: https://doi.org/10.5281/zenodo.25541657

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615896
