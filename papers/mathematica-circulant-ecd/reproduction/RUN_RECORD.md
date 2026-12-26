# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `mathematica-circulant-ecd-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 15/15 OK; the file set equals the list |
| C1 verification/CirculantEcdBounds.lean | PASS | 1.1 s | 'cert_strip_7_valid' depends on axioms: [propext] |
| C1 verification/CirculantEcdGluing.lean | PASS | 1.5 s | 'splice_induction_balanced' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C1 verification/CirculantEcdO4O5.lean | PASS | 0.4 s | 'prop2_simple_cycle_even_ge_4' depends on axioms: [propext, Quot.sound] |
| C1 verification/verify_circulant_ecd.py | PASS | 0.1 s | VERIFIED_OK circ_glued=132 torus_glued=64 crt_iso=True posctrl=2/2 negctrl=4/4 |
| C2 verification/CirculantEcdBounds.lean | PASS | 1.3 s | 'cert_torus_2x2_valid' depends on axioms: [propext] |
| C2 verification/CirculantEcdGluing.lean | PASS | 1.5 s | 'crt_step_morphisms' depends on axioms: [propext, Quot.sound] |
| C2 verification/CirculantEcdO4O5.lean | PASS | 0.4 s | 'prop2_index_shift_0_to_1' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_circulant_ecd.py | PASS | 0.1 s | VERIFIED_OK circ_glued=132 torus_glued=64 crt_iso=True posctrl=2/2 negctrl=4/4 |
| C3 verification/CirculantEcdBounds.lean | PASS | 1.1 s | 'merging_threshold_16' depends on axioms: [propext, Quot.sound] |
| C3 verification/CirculantEcdO4O5.lean | PASS | 0.3 s | 'lemma21_rotation_shift_exists' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C3 verification/verify_circulant_ecd.py | PASS | 0.1 s | VERIFIED_OK circ_glued=132 torus_glued=64 crt_iso=True posctrl=2/2 negctrl=4/4 |
| tectonic main.tex | PASS |  | 0 warnings, 8 pages |
