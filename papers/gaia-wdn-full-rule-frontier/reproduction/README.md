# Zero forcing and minimum sensor counts in elastic water column networks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/REPORT.md`
- `verification/WdnFullRuleSoundness.lean`
- `verification/mapping_wdn_full.md`
- `verification/verify_wdn_full.py`
- `verification/wdn_full_witnesses.json`
- `witnesses/hanoi_chain_map.json`
- `witnesses/wdn_full_witnesses.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/WdnFullRuleSoundness.lean`
- `python3 -I -B verification/verify_wdn_full.py`
- `lean -DwarningAsError=true verification/WdnFullRuleSoundness.lean`
- `python3 -I -B verification/verify_wdn_full.py`
