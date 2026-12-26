# Row-Deletion Fragility and Column-Deletion Recovery in Roux Binary Covering Arrays of Strength Three

**Version:** 1.0.2  
**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Affiliations:** B2AGI · TRANSOPERABILITY (https://www.transoperability.com/, https://www.transoperability.org/)  
**Concept DOI:** https://doi.org/10.5281/zenodo.25313491 (previous versions: v1.0.1 https://doi.org/10.5281/zenodo.25548813, v1.0.0 https://doi.org/10.5281/zenodo.25313492)

## Overview

This release analyzes single-row deletion fragility and minimal column-deletion recovery $\delta(r)$ across the 29-row Roux doubling array $C_{29,64} = R(M_{21}, M_2)$ and its 30-row extensions $A_{65}$ and $A_{66}$.

### Key Results
- **Lower-Row Twin Localization & 50% Collapse:** In $C_{29,64}$, every critical triple of every lower row $r \in \{21, \dots, 28\}$ contains a twin pair $\{j, j+32\}$, and an exact Hall-expansion bound forces $\delta(r) = 32$.
- **Top-versus-Bottom Fragility Paradox:** Upper rows $r \in \{9, \dots, 20\}$ have $416$--$478$ critical triples (nearly twice as many as the lower rows' $232$--$240$), yet constructive greedy hitting sets restore $\mathrm{CA}(28; 3, k', 2)$ with $\delta(r) \le 20$--$22$ ($42$--$44$ surviving columns), and explicit $28$-column deletion sets certify $\delta(r) \le 28 < 32$ for rows $r \in \{0, \dots, 8\}$.
- **Asymmetric Resilience in $A_{65}$ and $A_{66}$:** Deleting row $r = 29$ costs $\delta_{A_{65}}(29) = 1$ and $\delta_{A_{66}}(29) = 2$, whereas deleting any lower row $r \in \{21, \dots, 28\}$ still caps surviving twin pairs at $\le 15$ ($15$ or $14$).

## Contents

- `paper/main.tex` — LaTeX manuscript source (Version 1.0.2).
- `paper/main.pdf` — Deterministic 6-page compiled PDF.
- `verification/verify.py` — Standalone pure-integer read-only Python verifier (86 checks, including twin-pair structure/strength premises and CLI `--negative` mode).
- `witnesses/CA_29_3_64_2.txt`, `witnesses/CA_30_3_65_2.txt`, `witnesses/CA_30_3_66_2.txt` — Binary covering array witnesses.
- `witnesses/roux_row_deletion_witnesses.json` — Exact verified invariants and bounds.
- `witnesses/upper_rows_delete_sets.json` — Certified 28-column deletion sets for upper rows 0..8.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify.py
python3 -I -S -B -O -W error verification/verify.py
python3 -I -S -B -W error verification/verify.py --negative   # exits 1 when a witness bit is flipped
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617876
