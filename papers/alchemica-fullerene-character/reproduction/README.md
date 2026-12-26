# Signless Laplacian cospectrality and character collisions in \(C_{44}\) fullerene duals

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`1.0.3`).
- `paper/main.tex` — LaTeX source (`1.0.3`).
- `certificates/fullerene_char_proof.md`
- `proof_files/FullereneCharRefutation.lean`
- `raw/fullerene_c20_c60_scan.log`
- `raw/fullerene_char_scan.cpp`
- `verification/mapping_fullerene_char.md`
- `verification/verify_fullerene_char_v1.py`
- `verification/verify_line_graph_extension.py`
- `witnesses/fullerene_char_witnesses.json`

## Replay

Run from this folder (both Python verifiers reject command-line arguments and exit with status 2 if any argument is passed):

- Dual-mode verification (`-I -B` and `-I -B -O` run identical explicit checks without `assert` and yield identical output; `c60_log_*` tokens report log-parsed figures from `raw/fullerene_c20_c60_scan.log`, not independently re-enumerated counts):
  `python3 -I -B verification/verify_fullerene_char_v1.py`
  `python3 -I -B -O verification/verify_fullerene_char_v1.py`
  Expected output: `ALCHEMICA_FULLERENE_CHAR_VERIFIED c44_eq=True c44_555=2/0 unequal_ch_col=True c60_log_iso=5770 c60_log_diag_col=1 c60_log_nondiag_col=0`
- Dual-mode exact integer verification (`-I -B` and `-I -B -O` yield identical output):
  `python3 -I -B verification/verify_line_graph_extension.py`
  `python3 -I -B -O verification/verify_line_graph_extension.py`
  Expected output: `LINE_GRAPH_EXTENSION_VERIFIED n=24 m=66 sylvester_deg=66 L_cospectral=True L_deg8_tris=2/0 distinct_control_pair=True`
- Lean 4 kernel check (requires Lean 4.35.0; not re-run in this build environment where `lean` is absent):
  `$HOME/.elan/bin/lean proof_files/FullereneCharRefutation.lean`

Concept DOI (all versions): https://doi.org/10.5281/zenodo.24706019
Previous version archive (1.0.2): https://doi.org/10.5281/zenodo.25536020

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613877
