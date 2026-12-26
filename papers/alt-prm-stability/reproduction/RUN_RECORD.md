# Run record — version 1.0.4, 13 December 2026

Replayed from a fresh clean-room extraction of the `1.0.4` archive.

| Step | Result | Evidence |
| --- | --- | --- |
| SHA-256 manifest | PASS | `12/12` files (`sha256sum -c SHA256SUMS`) |
| Threshold cubic verifier (`verify_threshold_cubic.py`, `-I -B` vs `-I -B -O`) | PASS | `THRESHOLD_CUBIC_PASS rationals=1006 real_regime=23 conjugate_regime=983 sqrt2_double_root=1 schur_checks=1006` (0-diff; AST: `floats=0 asserts=0 divs=0`) |
| Dynamics & Jury verifier (`verify_alt_prm_round26_v1.py`, `-I -B`) | PASS | `VERIFIED_OK jury=28 a1_scale=7 k19=5` |
| PDF build (`pdflatex` 3-pass) | PASS | `17` pages, `0` errors, `0` overfull hboxes |
| Lean 4.35.0 (`AltPrmStability.lean`, `C3/Proof.lean`) | NOT RE-RUN ON VM | Preserved verbatim from `v1.0.3` (Lean 4 is not installed on this VM) |
