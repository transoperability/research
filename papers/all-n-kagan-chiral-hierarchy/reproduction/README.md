# All-n Conserved-Pool Chiral Amplification Envelope Hierarchy (Version 1.0.4)

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · www.transoperability.com · www.transoperability.org · ORCID `0009-0007-6512-3326`
- **Concept DOI:** `10.5281/zenodo.25604430` (previous Version 1.0.3: `10.5281/zenodo.25643001`)

## Contents
- `paper/paper.pdf` — compiled manuscript (6 pages, A4, `pdfTeX`)
- `paper/paper.tex` — LaTeX source
- `paper/fig_hierarchy.pdf` — vector figure for Table 1 / Figure 1
- `verification/verify_all_n_kagan_oligomer_chiral_ceiling_addendum.py` — primary exact rational verifier (2,363 checks; internal comments refer to the envelope suites by historical shorthand)
- `verification/verify_ml4_refined_witnesses.py` — refined `n=4` witness verifier (6 checks)
- `verification/verify_monomer_dimer.py` — companion `n=2` exact rational verifier (192 checks)
- `verification/verify_monomer_dimer.c` — C companion verifier
- `verification/AllNKaganOligomerChiralCeilingAddendum.lean` — bundled Lean 4 lemmas (polynomial identities and sign lemmas; not re-run in this build container)
- `verification/MonomerDimerPhaseCeilings.lean` — bundled companion Lean 4 file (not re-run in this build container)
- `CHANGELOG.md` — version-to-version revision log
- `RUN_RECORD.md` — build and verification record
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 checksums for all archive files

## Reproducing Checks
```bash
python3 -I -B -W error verification/verify_all_n_kagan_oligomer_chiral_ceiling_addendum.py
python3 -I -B -W error verification/verify_ml4_refined_witnesses.py
python3 -I -B -W error verification/verify_monomer_dimer.py
```
Each Python verifier also accepts `--negative` (exits `1` after verifying adversarial counterexample rejection) and rejects unknown flags (exits `2`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25645651
