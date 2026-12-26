# The Behind-First End-of-Game Law: A Variance Lock, Profile-Dependent Constants, and a Smooth Counterexample

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Websites: www.transoperability.com · www.transoperability.org
ORCID: 0009-0007-6512-3326
Version: 1.0.2 (26 December 2026)
Concept DOI: https://doi.org/10.5281/zenodo.25634622
Previous version (1.0.1): https://doi.org/10.5281/zenodo.25637814

## Contents

- `paper/behind-first-end-of-game-law-1.0.2.pdf`: Preprint manuscript (A4).
- `paper/main.tex`: LaTeX source for the manuscript.
- `independent_check_behind_first.py`: Verifier of record (Python 3 standard library, exact `Fraction` arithmetic in sections `[A]`–`[E]`, 400-digit `Decimal` exploration in section `[F]`, strict failure counts, `--negative` self-test exiting `1`, unknown flags exiting `2`).
- `verify_behind_first_law.py`: Auxiliary exact rational checker.
- `verify_behind_first_law.c`: Auxiliary ISO C99 integer checker.
- `verify_behind_first_law.lean`: Companion Lean 4 file checking list identities, scalar inequalities, and five exact finite game runs (the behind-first game itself is not modelled in Lean).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Changes from version 1.0.1 to 1.0.2.
- `RUN_RECORD.md`: Execution and verification summary.
- `SHA256SUMS`: SHA-256 checksums for all files in this archive.

## Reproduction

Run the verifier of record (no external dependencies):

```bash
python3 -I -S -B -W error independent_check_behind_first.py
python3 -I -S -B -W error independent_check_behind_first.py --negative
```

Verify archive checksums:

```bash
sha256sum -c SHA256SUMS
```

## Acknowledgments and AI tools

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641643
