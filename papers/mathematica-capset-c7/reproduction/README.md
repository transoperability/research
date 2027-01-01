# Hyperplane constraints on \(288\)-point caps in \(\AG(7,3)\)

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`Version 1.0.10`).
- `paper/main.tex` — LaTeX source.
- `verification/verify_capset_c7.py` — baseline diagram/Hill-cap verifier (v1.0.0/v1.0.1).
- `verification/verify_capset_c7_v2.py` — baseline Fourier/slice verifier (v1.0.1).
- `verification/verify_prop3_sensitivity.py` — Proposition 3 maximizer & sensitivity verifier (v1.0.2).
- `verification/verify_v103_profile_frequency.py` — Proposition 4 profile-frequency verifier (v1.0.3).
- `verification/verify_v104_joint_polytope.py` — Proposition 5 joint integer polytope (3,771 lattice points) verifier (v1.0.4).
- `verification/verify_v105_c7_287.py` — Proposition 6 `(111, 110, 67)` exclusion & `c_7 <= 287` verifier (v1.0.5).
- `verification/verify_v106_c7_287_constraints.py` — Propositions 7–8 `s=287` `(112, 109, 66)` exclusion & supporting-edge direction bounds verifier (v1.0.6).
- `verification/verify_v107_c7_287_forced_110.py` — Propositions 9–10 `s=287` forced `a >= 110` counts & near-balanced direction lower bounds verifier (v1.0.7).
- `verification/verify_v108_c7_287_joint_bounds.py` — Propositions 11–12 `s=287` joint `(111,110,66)`–`(112,108,67)` trade-off, no-`(111,110,66)` dichotomy, and forced `a >= 109` bounds verifier (v1.0.8).

## Replay

Run from this folder after checking `sha256sum -c SHA256SUMS`:

- `/usr/bin/python3 -I -B -O verification/verify_capset_c7.py`
- `/usr/bin/python3 -I -B -O verification/verify_capset_c7_v2.py`
- `/usr/bin/python3 -I -B -O verification/verify_prop3_sensitivity.py`
- `/usr/bin/python3 -I -B -O verification/verify_v103_profile_frequency.py`
- `/usr/bin/python3 -I -B -O verification/verify_v104_joint_polytope.py`
- `/usr/bin/python3 -I -B -O verification/verify_v105_c7_287.py`
- `/usr/bin/python3 -I -B -O verification/verify_v106_c7_287_constraints.py`
- `/usr/bin/python3 -I -B -O verification/verify_v107_c7_287_forced_110.py`
- `/usr/bin/python3 -I -B -O verification/verify_v108_c7_287_joint_bounds.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25668510
