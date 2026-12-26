# A DRAT certificate for A3(5,3) = 18 and exclusion of the (20,25) split in K(1,5)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Project: https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper (v1.0.4).
- `paper/main.tex` — LaTeX source.
- `certificates/a3_5_3_ge19.drat` — DRAT unsatisfiability certificate for $A_3(5,3) \le 18$.
- `certificates/k15_proof.md` — proof summary.
- `inputs/a3_5_3_ge19.cnf` — SAT encoding for $A_3(5,3) \ge 19$ with $00000$ pinned.
- `verification/mapping_k15_v1.md` — verification mapping.
- `verification/verify_k15_dependency_v2.py` — pure-integer dependency-separation and preprocessing verifier (no external solver dependencies).
- `verification/verify_k15_v1.py` — full Kissat + HiGHS verifier.
- `witnesses/k15_witnesses.json` — baseline witnesses and split records.

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS`
- `python3 -I -S -B -W error verification/verify_k15_dependency_v2.py`
- `python3 -I -S -B -O -W error verification/verify_k15_dependency_v2.py`
- `drat-trim inputs/a3_5_3_ge19.cnf certificates/a3_5_3_ge19.drat` (requires `drat-trim`)
- `python3 -I -B verification/verify_k15_v1.py` (requires `kissat`, `numpy`, `scipy`)

Preprint (Zenodo DOI pending); Concept DOI: https://doi.org/10.5281/zenodo.24705568

## Companion Certificate Dataset
To keep the main reproduction archive compact (< 1 MB), the large SAT/DRAT artifacts (`inputs/a3_5_3_ge19.cnf` and `certificates/a3_5_3_ge19.drat`) are stored in the companion archive `informatica-k15-mixed-covering-certificates-1.0.4.zip`. Unpack it at the archive root to replay the full CNF/DRAT checks.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613942
