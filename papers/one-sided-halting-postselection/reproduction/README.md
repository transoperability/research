# Signed cancellation in one-sided halting-postselection samples

Version: 1.0.6 (24 December 2026)

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `proof_files/PostselectionNesting.lean`
- `proof_files/mapping_math_postselection.md`
- `proof_files/postselection_nesting_proof.md` (marked `SKETCHED` to match Appendix A.3)
- `verification/verify_postselection_v1.py`
- `verification/verify_constant_block_v1.py`
- `witnesses/postselection_witnesses.json`

## Replay

Run from this folder:

- `lean proof_files/PostselectionNesting.lean && echo LEAN_OK`
- `python3 -I -S -B -W error verification/verify_postselection_v1.py`
- `python3 -I -S -B -W error verification/verify_constant_block_v1.py`

- Author websites: https://www.transoperability.com/ · https://www.transoperability.org/

Previous version (v1.0.5): https://doi.org/10.5281/zenodo.25552011
Earlier version (v1.0.4): https://doi.org/10.5281/zenodo.25245887

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602577
