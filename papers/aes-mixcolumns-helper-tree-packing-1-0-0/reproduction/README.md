# AES MixColumns row weights and helper-tree packing

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `DISCOVERY.md`
- `GIANTS.md`
- `certificates/AesMixColGlobalLB55.lean`
- `verification/lean_scope.md`
- `verification/verify_aes_mixcol_global_lb55.py`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_aes_mixcol_global_lb55.py`
- `lean -DwarningAsError=true certificates/AesMixColGlobalLB55.lean`
