# Frame–Stewart transfers through fourteen disks on five and six pegs

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/frame_stewart_proof.md`
- `inputs/PRESEAL.md`
- `inputs/PRESEAL.sha256`
- `proof_files/mapping_frame_stewart.md`
- `raw/hanoi_quotient_bfs.c`
- `verification/FrameStewartSoundness.lean`
- `verification/verify_frame_stewart.py`
- `witnesses/hanoi_quotient_certs.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/FrameStewartSoundness.lean`
- `/usr/bin/python3 -I -B verification/verify_frame_stewart.py`
- `/usr/bin/python3 -I -B verification/verify_frame_stewart.py`
- `/usr/bin/python3 -I -B verification/verify_frame_stewart.py`
