# Uniqueness of the 4-Player Osborne–Kats Sequential Electoral Competition Game Across All Symmetric Log-Concave Voter Distributions

**Version:** 1.0.1 (21 December 2026)  
**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Primary Literature Source:** José Correa & Martin J. Osborne (2026), *Non-median outcomes in the subgame perfect equilibria of a model of sequential electoral competition: counterexamples to a conjecture*, https://arxiv.org/abs/2612.23214v1

## Contents

- `paper/main.tex` — Complete LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF manuscript (Version 1.0.1, 21 December 2026).
- `formal/SymmetricLogConcaveOsborne4Addendum.lean` — Pure-`Init` Lean 4 formalization (15 theorems, zero `sorry`, `-DwarningAsError=true`).
- `verification/verify_symmetric_logconcave_osborne4_addendum.py` — Exact rational (`fractions.Fraction`) verification script (1,313/1,313 checks passing across Suites 1–4, plus 3 negative controls).
- `RUN_RECORD.md` — Verification commands, exit codes, and SHA-256 digests.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — Integrity checksums for all files in this package.

## Quick Verification

```bash
python3 -I -B verification/verify_symmetric_logconcave_osborne4_addendum.py
python3 -I -B -O verification/verify_symmetric_logconcave_osborne4_addendum.py
```

Both modes produce identical stdout (`1,313 / 1,313 PASS`, exit code `0`).

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489300
