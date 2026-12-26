# Exact Global Trisecant Classification, Countermonotone Identification, and Exponential Non-Identifiability in Finite Luce Mixtures

**Version:** 1.0.0 (18 December 2026)  
**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Primary Literature Source:** Elchin Suleymanov (2026), *Generic Identification of Finite Luce Mixtures from Menu Variation*, https://arxiv.org/abs/2612.24954v1

## Contents

- `paper/main.tex` — Complete LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF manuscript (Version 1.0.0, 18 December 2026).
- `formal/LuceMixtureTrisecantClassificationAddendum.lean` — Pure-`Init` Lean 4 formalization (10 theorems, zero `sorry`, `-DwarningAsError=true`).
- `verification/verify_luce_mixture_trisecant_classification_addendum.py` — Exact rational (`fractions.Fraction`) verification script (2,512/2,512 checks passing across Suites 1–3, plus 3 negative controls).
- `RUN_RECORD.md` — Verification commands, exit codes, and SHA-256 digests.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — Integrity checksums for all files in this package.

## Quick Verification

```bash
python3 -I -B verification/verify_luce_mixture_trisecant_classification_addendum.py
python3 -I -B -O verification/verify_luce_mixture_trisecant_classification_addendum.py
```

Both modes produce identical stdout (`2,512 / 2,512 PASS`, exit code `0`).

## Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25406518
