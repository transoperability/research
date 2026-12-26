# Four-slot obstructions and residue bounds for fault-tolerant Nyquist cadences

Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/
Keywords: B2AGI; Transoperability; Theory of Transoperability; ToT

- `paper/main.pdf` — the paper (Version 1.0.4, 23 December 2026).
- `proof_files/AstraNyquistCadence.lean`
- `verification/verify_nyquist_exact_v2.py` — pure Python 3.9+ stdlib exact integer/rational verifier (`-I -B` and `-I -B -O`).
- `verification/verify_nyquist_revision_v3.py` — pure Python 3.9+ stdlib exact rational verifier for the two-prime fractional-vs-integer gap examples and the `W15`/`W30` witnesses (`-I -B` and `-I -B -O`).
- `verification/verify_astra_nyquist_v1.py` — NumPy/SciPy HiGHS MILP + Dinic verifier (`-I -B` and `-I -B -O`).
- `witnesses/astra_nyquist_witnesses.json`

## Replay

Run from the extracted archive root:

```sh
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_nyquist_exact_v2.py
python3 -I -B -O verification/verify_nyquist_exact_v2.py
python3 -I -B verification/verify_nyquist_revision_v3.py
python3 -I -B -O verification/verify_nyquist_revision_v3.py
python3 -I -B verification/verify_astra_nyquist_v1.py
python3 -I -B -O verification/verify_astra_nyquist_v1.py
lean proof_files/AstraNyquistCadence.lean
```

Previous public version (1.0.3): https://doi.org/10.5281/zenodo.25278532
Concept DOI: https://doi.org/10.5281/zenodo.24706781

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650958
