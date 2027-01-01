# Half-angle and Jury identities for alternating predictive regret matching+ (v1.0.4)

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- **Zenodo baseline record**: https://doi.org/10.5281/zenodo.24976494
- **Project**: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `paper/main.pdf` — the paper (`1.0.4`).
- `proof_files/AltPrmStability.lean`
- `proof_files/C3/Proof.lean`
- `proof_files/alt_prm_stability_proof.md`
- `proof_files/mapping_alt_prm.md`
- `verification/verify_alt_prm_round26_v1.py`
- `verification/verify_threshold_cubic.py` — pure-rational verifier for Theorem 2 (threshold cubic factorization, discriminant classification across $\lambda = (\sqrt{2}-1)/4$, open-unit-disk confinement, and crossing derivative $dz/d\mu = -k^3/(8\lambda)$).
- `witnesses/alt_prm_stability_witnesses.json`

## Replay

Run from this folder after checking `sha256sum -c SHA256SUMS`:

- `lean proof_files/AltPrmStability.lean && echo LEAN_OK` (Lean 4.35.0)
- `python3 -I -B verification/verify_alt_prm_round26_v1.py`
- `python3 -I -B verification/verify_threshold_cubic.py`
- `python3 -I -B -O verification/verify_threshold_cubic.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25243257
