# Stable realizability of preferred and stage families on nine arguments with a chosen stable extension

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/compact_af_sec62_n9_full_proof.md`
- `proof_files/CompactAFSec62N9Full.lean`
- `raw/manifest.json`
- `verification/mapping_compact_af_sec62_n9_full.md`
- `verification/n9_full_input_SHA256SUMS.txt`
- `verification/verify_compact_af_sec62_n9_full.py`
- `verification/verify_n9_orbits_20261203.py`
- `witnesses/sec62_n9_asym_orbits.json.xz`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62N9Full.lean`
- `test -f certificates/compact_af_sec62_n9_full_proof.md && echo CERT_DOC_OK`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62N9Full.lean`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_n9_orbits_20261203.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62N9Full.lean`
- `test -f certificates/compact_af_sec62_n9_full_proof.md && echo CERT_DOC_OK`
