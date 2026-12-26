# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `musica-fourier-vl-bound-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 15/15 OK; the file set equals the list |
| C1 verification/FourierVoiceLeadingBound.lean | PASS | 1.1 s | 'gamma3_strict_bound' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_musica_fourier_v1.py | PASS | 0.2 s | ALL_VERIFIED tri12=8+4 tri18=15+9+3nodes tet12=15+3+11nodes min_nodal_L2sq=0.666667 |
| C4 verification/verify_c4_timebounds.py | PASS | 0.5 s | MAX_ABS_DIFF=2.66e-15 |
| C4_FINITE verification/verify_c4_timebounds.py | PASS | 0.7 s | MAX_ABS_DIFF=2.66e-15 |
| C5 verification/verify_musica_elastica_v1.py | PASS | 1.6 s | ALL_VERIFIED c4_diff=2.66e-15 C_elastica=2.848129 C_sine=2.891593 4C=11.392514 micro=30 macro_q2=8 |
| tectonic main.tex | PASS |  | 0 warnings, 12 pages |
