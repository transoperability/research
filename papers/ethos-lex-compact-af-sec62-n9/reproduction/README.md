# Preferred and stable compact signatures separate on nine arguments

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/compact_af_sec62_n9_proof.md`
- `proof_files/CompactAFSec62N9.lean`
- `raw/A_t1.lrat.xz`
- `raw/t6_nowa.lrat.xz`
- `raw/t7_nowa.lrat.xz`
- `raw/t8.lrat.xz`
- `raw/wit_t2_nostb.lrat.xz`
- `raw/wit_t2_nostg.lrat.xz`
- `raw/wit_t4_nostb.lrat.xz`
- `raw/wit_t4_nostg.lrat.xz`
- `raw/wit_t5_nostb.lrat.xz`
- `raw/wit_t5_nostg.lrat.xz`
- `verification/mapping_compact_af_sec62_n9.md`
- `verification/verify_compact_af_sec62_n9.py`

## Replay

Run from this folder:

- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62N9.lean`
- `test -f certificates/compact_af_sec62_n9_proof.md && echo CERT_DOC_OK`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFSec62N9.lean`
- `env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O verification/verify_compact_af_sec62_n9.py`
- `test -f certificates/compact_af_sec62_n9_proof.md && echo CERT_DOC_OK`
