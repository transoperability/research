# Three nodal curves and a sharp evenness bound for trichord Fourier glides

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/musica_fourier_proof.md`
- `certificates/musica_fourier_proof_v2.md`
- `raw/FINITE_WITNESS_CHECK.log`
- `verification/FourierVoiceLeadingBound.lean`
- `verification/__pycache__/verify_c4_timebounds.cpython-312.pyc`
- `verification/mapping_musica_fourier.md`
- `verification/verify_c4_timebounds.py`
- `verification/verify_musica_elastica_v1.py`
- `verification/verify_musica_fourier_v1.py`
- `witnesses/musica_elastica_witnesses.json`
- `witnesses/musica_fourier_witnesses.json`

## Replay

Run from this folder:

- `$HOME/.elan/bin/lean verification/FourierVoiceLeadingBound.lean`
- `python3 -I verification/verify_musica_fourier_v1.py`
- `python3 -I verification/verify_c4_timebounds.py`
- `python3 -I verification/verify_c4_timebounds.py`
- `python3 -I verification/verify_musica_elastica_v1.py`
