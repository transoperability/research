# The Second Tetratriacontic Level Modulo 3^105 (Reproduction Package, 1.0.1)

Reproduction archive for:

> **The Second Tetratriacontic Level Modulo $3^{105}$: $(5,5,6)$ Surge of $Q_9(\sigma)^{34}$ to $46/52$, Twin-Gap Closure of $Q_{243}(\sigma)^{33}$ to $52/54$, and $43/120$ Truncation Jump, with the Promoted $B_{22}$ Block Defect at Valuation $109$**

- Concept DOI: `10.5281/zenodo.25539431`
- Prior release (1.0.0) DOI: `10.5281/zenodo.25539434`

## Contents

- `paper/main.tex` — LaTeX source (4 pages, compiles cleanly with `pdflatex`)
- `paper/main.pdf` — compiled manuscript PDF
- `paper/fig1_tetratriacontic_3p105.pdf` — vector figure
- `paper/generate_fig.py` — figure regeneration script
- `verification/verify_mod125236737537878753441860054533045969266612127846243_tetratriacontic.py` — exact-integer/rational verifier (`103/103 PASS`)
- `RUN_RECORD.md` — verification log and hashes
- `CHANGELOG.md` — version history
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — checksums of all other files in this archive

## Running the Verifier

```bash
python3 -I -B verification/verify_mod125236737537878753441860054533045969266612127846243_tetratriacontic.py
python3 -I -B -O verification/verify_mod125236737537878753441860054533045969266612127846243_tetratriacontic.py
```

Both modes produce identical output (`PASSED=103 FAILED=0`, `VERIFY_STATUS=PASS`, SHA-256 `06a67b391ee4519757e3e3d041a9479ffdd9b5bf987b92867c94d73204988587`).
Negative mutations `--mutate 1`, `--mutate 2`, `--mutate 3` exit with code `1`.
Invalid CLI arguments print usage to `stderr` and exit with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627296
