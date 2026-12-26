# Weak and ordinary Pareto optimality under EF1 on six goods

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea, ORCID 0009-0007-6512-3326
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.24705146 (previous public release v1.0.2: https://doi.org/10.5281/zenodo.24978149)

## Files

- `paper/main.pdf` — compiled paper (16 pages).
- `paper/main.tex` — LaTeX source.
- `certificates/m4_13_po.cnf`, `certificates/m4_13_po.drat`
- `certificates/m4_22_po.cnf`, `certificates/m4_22_po.drat`
- `certificates/m4_general_po.cnf`, `certificates/m4_general_po.drat`
- `certificates/m5_14_po.cnf`, `certificates/m5_14_po.drat`
- `certificates/m5_23_po.cnf`, `certificates/m5_23_po.drat`
- `certificates/m6_15_po.cnf`, `certificates/m6_15_po.drat`
- `certificates/m6_24_po.cnf`, `certificates/m6_24_po.drat`
- `certificates/m6_33_po.cnf`, `certificates/m6_33_po.drat`
- `certificates/m7_16_po.cnf`, `certificates/m7_16_po.drat`
- `certificates/m7_16_wpo.cnf`, `certificates/m7_16_wpo.drat`
- `certificates/m7_25_po.cnf`, `certificates/m7_25_po.drat`
- `certificates/m7_25_wpo.cnf`, `certificates/m7_25_wpo.drat`
- `certificates/m7_34_wpo.cnf`, `certificates/m7_34_wpo.drat`
- `verification/submod_farkas_certs.json`
- `verification/verify_submod_ef1_po.py`
- `verification/verify_ties_and_goods.py`
- `witnesses/submod_witnesses.json`

Note: The historical certificate generator `build_submod_certs.py` (which invoked OR-Tools, PySAT, Kissat, and `drat-trim`) remains archived in the previous public release v1.0.2 (`doi:10.5281/zenodo.24978149`). This 1.0.3 replay bundle ships exclusively portable, standard-library, read-only Python verifiers.

## Replay

Run from this folder:

1. `sha256sum -c SHA256SUMS`
2. `python3 -I -B verification/verify_ties_and_goods.py` (and with `-O`)
3. `python3 -I -B verification/verify_submod_ef1_po.py` (and with `-O`)
4. `sh -c 'for c in certificates/*.cnf; do drat-trim "$c" "${c%.cnf}.drat" || exit 1; done'` (requires `drat-trim` on `PATH`)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615505
