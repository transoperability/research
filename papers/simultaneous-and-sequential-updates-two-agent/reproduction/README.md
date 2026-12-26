# Simultaneous and sequential updates, two-agent obstructions and a look-ahead family in Kowalski and Sadri's KELPS

Version 1.0.5 (2026-12-25)
Concept DOI: https://doi.org/10.5281/zenodo.24989610
Previous version (v1.0.4): https://doi.org/10.5281/zenodo.25614264

An exact criterion for equality of simultaneous and sequential state-independent updates, its finite multi-bundle generalization via backward greedy peeling and an exchange argument, a two-agent composition instance, and an explicit finite look-ahead family. This revision applies corrections from post-release review.

## Replay

From the extracted directory, check `shasum -a 256 -c SHA256SUMS` and run the following commands. Use the versions specified in the paper.

- `python3 -I -B verification/successor_checks/verify_v13_kelps_multiagent_hka.py`
- `python3 -I -B verification/independent_checks/verify_kelps_hka_independent.py`
- `python3 -I -B verification/independent_checks/verify_multi_bundle_order.py`

Formal checks use Lean 4.35.0 (Init-Only; no Mathlib required). Check these files separately:
- `certificates/KelpsMultiAgentHkaFormal.lean`

## Reference

- https://arxiv.org/abs/1601.00529
- https://doi.org/10.5281/zenodo.25267558 (v1.0.2)
- https://doi.org/10.5281/zenodo.25261282 (v1.0.1)
- https://doi.org/10.5281/zenodo.24989611 (v1.0.0)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618320 (placeholder; previous v1.0.4: https://doi.org/10.5281/zenodo.25614264)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618320
