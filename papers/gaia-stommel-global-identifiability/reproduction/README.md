# Temperature-preserving reflection and invariant curves in the nonsmooth Stommel two-box model

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `raw/REPORT.md`
- `verification/StommelNonsmoothIdentifiability.lean`
- `verification/lean_scope.md`
- `verification/verify_stommel_identifiability_20261203.py`
- `witnesses/stommel_identifiability_certificates.json`

## Replay

Run from this folder:

- `"$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin/lean" -DwarningAsError=true verification/StommelNonsmoothIdentifiability.lean`
- `/usr/bin/python3 -I -B verification/verify_stommel_identifiability_20261203.py`
