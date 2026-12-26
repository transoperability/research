# Exact Partial-Wave Unitarity, Vertex Degeneracy, Positivity-Wedge Endpoints, and Interference Brackets for Diphoton-Plus-Missing-Energy aQGCs at Muon Colliders

- **Author:** Henry Chan Jung (B2AGI, TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.0 (December 2026)
- **License:** CC-BY-4.0
- **Primary reference:** Y.-C. Guo, J.-M. Wang, and J.-C. Yang, *Probing anomalous quartic gauge couplings with diphotons and missing energy at muon colliders*, `arXiv:2612.26827v1` (hep-ph, 16 Dec 2026).

## Build Record

- **PDF:** `main.pdf` (6 pages, A4, 515853 bytes)
- **PDF SHA-256:** `e2a5519f8db7def95b423fbdbb2f6741b3bf3094d1bfa618f135e13f61687022`
- **Tool / Producer:** `pdflatex` / `pdfTeX-1.40.24`
- **CreationDate:** `Thu Dec 24 16:35:25 2026 UTC`

## Reproduction Commands

```bash
sha256sum -c SHA256SUMS

python3 -I -B src/check_independent_aqgc_muon.py
python3 -I -B -O src/check_independent_aqgc_muon.py
for k in 1 2 3 4; do python3 -I -B src/check_independent_aqgc_muon.py --mutate $k; done  # each exits 1

python3 -I -B src/verify_aqgc_muon_collider_a.py
python3 -I -B -O src/verify_aqgc_muon_collider_a.py
for k in 1 2 3 4; do python3 -I -B src/verify_aqgc_muon_collider_a.py --mutate $k; done   # each exits 1

python3 -I -B src/verify_aqgc_muon_collider_b.py
python3 -I -B -O src/verify_aqgc_muon_collider_b.py
python3 -I -B src/verify_aqgc_muon_collider_b.py --negative                               # exits 1
for k in 1 2 3 4; do python3 -I -B src/verify_aqgc_muon_collider_b.py --mutate $k; done   # each exits 1

gcc -std=c99 -O2 -Wall -Wextra -Werror -o verify_aqgc_muon_c src/verify_aqgc_muon_c.c
./verify_aqgc_muon_c             # SUMMARY | PASSED=5 | FAILED=0 (exit 0)
./verify_aqgc_muon_c --negative  # SUMMARY | PASSED=4 | FAILED=1 (exit 1)
```

`src/AqgcMuonCollider.lean` is a pure-`Init` Lean 4.35 formalization (6 theorems, 0 `sorry`, zero Mathlib); `lean` is not installed on the packaging host, so Lean compilation was not re-executed during packaging.

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616583
