# Cyclotomic case counts, aperiodic complement exclusions and Vuza spectra

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `paper/main.tex` — LaTeX source.
- `certificates/REPORT.md`
- `verification/CovenMeyerowitzSoundness.lean`
- `verification/mapping_musica_vuza.md`
- `verification/musica_vuza_t2_certs.json.gz`
- `verification/verify_musica_vuza.py`
- `verification/verify_musica_vuza_v2.py`
- `verification/verify_boundary_cyclotomic_vs_aperiodic.py`
- `SHA256SUMS`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/CovenMeyerowitzSoundness.lean`
- `python3 -I -B -O verification/verify_musica_vuza.py`
- `python3 -I -B -O verification/verify_boundary_cyclotomic_vs_aperiodic.py`

Use Lean 4.35.0 and Python 3. Install drat-trim on the executable search path. Run the commands at the root of the unpacked directory.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25236239
