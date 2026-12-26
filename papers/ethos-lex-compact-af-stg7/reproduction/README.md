# The minimum order of a compact stage signature without a stable realization is seven

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/compact_af_stg7_proof.md`
- `certificates/n5_non_sym_stg.lrat.xz`
- `certificates/n6_non_sym_stg_orb.lrat.xz`
- `certificates/s7a_prf.lrat.xz`
- `certificates/s7a_stb.lrat.xz`
- `certificates/s7b_prf.lrat.xz`
- `certificates/s7b_stb.lrat.xz`
- `proof_files/CompactAFStg7.lean`
- `verification/mapping_compact_af_stg7.md`
- `verification/verify_compact_af_stg7.py`
- `witnesses/stg7_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_compact_af_stg7.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFStg7.lean`
- `test -f certificates/compact_af_stg7_proof.md && echo CERT_DOC_OK`
- `python3 -I -B -O verification/verify_compact_af_stg7.py`
- `"$HOME/.elan/bin/lean" -DwarningAsError=true proof_files/CompactAFStg7.lean`
- `test -f certificates/compact_af_stg7_proof.md && echo CERT_DOC_OK`
