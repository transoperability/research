# Involution-Count Obstructions, Non-Normal Transversals, and Hybrid Resolvability Across All 14 Groups of Order 16

- **ID:** `SELF-24864452-H2` (`1.0.2`, 24 December 2026)
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Concept DOI:** `https://doi.org/10.5281/zenodo.25316404`
- **Prior public versions:** v1.0.1 (`https://doi.org/10.5281/zenodo.25548259`), v1.0.0 (`https://doi.org/10.5281/zenodo.25316405`)
- **Companion (ternary 9x9):** `SELF-24864452` (`v1.0.1`, DOI `10.5281/zenodo.24985507`, Concept DOI `10.5281/zenodo.24864452`)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript (compiled with `pdflatex`, 2 passes).
- `verification/verify_order16_acfu.py`: Pure-integer, read-only stdlib verifier covering all 14 groups of order 16 (asserting 14 distinct signatures, all 14 involution counts & abelian flags, Q16 omitted-set decomposition `128+128+64x4`, primal/dual `4K4` equivalence across all 512 Q16 blocks, and `--negative 1|2` negative controls).
- `witnesses/order16_acfu_classification.json`: Exhaustive classification and verified witness partitions (`4! = 24` ordered partitions per unordered partition).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_order16_acfu.py
python3 -I -S -B -O -W error verification/verify_order16_acfu.py
python3 -I -S -B -W error verification/verify_order16_acfu.py --negative 1   # expects exit 1
python3 -I -S -B -W error verification/verify_order16_acfu.py --negative 2   # expects exit 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602131
