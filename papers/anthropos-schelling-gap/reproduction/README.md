# Vanishing investment costs in a two-neighbourhood Schelling game

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

Homepages:
- https://www.transoperability.com/
- https://www.transoperability.org/

Keywords: Schelling bounded neighbourhood games, Nash equilibrium, tie-breaking, investment cost

- `paper/main.pdf` — the paper (1.0.7; revised following post-release review of v1.0.6, `doi:10.5281/zenodo.25548778`).
- Concept DOI: `10.5281/zenodo.24704421`
- Previous version (v1.0.6): `doi:10.5281/zenodo.25548778`
- `certificates/schelling_5_8_theorem_proof.md`
- `certificates/schelling_5_8_theorem_proof_v2.md`
- `certificates/schelling_5_8_theorem_proof_v3.md`
- `certificates/schelling_5_8_theorem_proof_v4.md`
- `proof_files/C1/Proof.lean`
- `proof_files/C2/Proof.lean`
- `proof_files/C3/Proof.lean`
- `verification/quadratic_and_ramp_witnesses.json`
- `verification/replay_schelling_checks.py`
- `verification/verify_schelling_gap.py`
- `verification/verify_schelling_gap_v2.py`
- `verification/verify_schelling_gap_v3.py`
- `verification/verify_schelling_gap_v4.py`
- `verification/verify_vanishing_cost_tiebreak.py` (pure-integer dual-mode Python verifier; 1 tie-break boundary perturbation check)
- `verification/verify_lipschitz_and_concave_fig6_20261215.py` (pure-integer dual-mode Python verifier for L-Lipschitz and concave lower bounds on Figure 6; 3 counterexamples)
- `witnesses/schelling_witnesses.json`

## Replay

Run from this folder:

- `python3 -I -B verification/verify_schelling_gap_v4.py --all`
- `python3 -I -B verification/replay_schelling_checks.py`
- `python3 -I -B verification/verify_vanishing_cost_tiebreak.py`
- `python3 -I -B verification/verify_lipschitz_and_concave_fig6_20261215.py`

Concept DOI: https://doi.org/10.5281/zenodo.24704421

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602389
