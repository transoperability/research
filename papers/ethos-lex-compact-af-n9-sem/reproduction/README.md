# Stable extensions in admissible-compact argumentation frameworks on nine arguments

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/compact_af_n9_sem_proof.md`
- `proof_files/CompactAFN9Sem.lean`
- `raw/n9_c3.lrat.xz`
- `raw/n9_c5.lrat.xz`
- `raw/n9_c7.lrat.xz`
- `raw/n9_c9.lrat.xz`
- `verification/mapping_compact_af_n9_sem.md`
- `verification/verify_compact_af_n9_sem.py`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFN9Sem.lean`
- `test -f certificates/compact_af_n9_sem_proof.md && echo CERT_DOC_OK`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFN9Sem.lean`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_compact_af_n9_sem.py`
- `test -f certificates/compact_af_n9_sem_proof.md && echo CERT_DOC_OK`
