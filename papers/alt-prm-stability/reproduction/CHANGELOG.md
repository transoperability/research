# Changelog

## 1.0.4 — 2026-12-13
- Promoted the real-parameter Schur interval argument from Appendix A into the main body as **Theorem 2** (`\label{thm:schur}` in Section 3), adding the complete threshold-gain factorization $P_{\lambda,\mu_*}(z) = (z+1)(z^2 + dz + a_0)$ ($k = 1+2\lambda$, $\mu_* = 4/k^2$, $d = (1-4\lambda-8\lambda^2)/k^2$, $a_0 = 4\lambda^2/k^2$), quadratic discriminant $\Delta(\lambda) = (1-8\lambda-16\lambda^2)/k^4$, full classification of the two remaining open-unit-disk roots across $\lambda = (\sqrt{2}-1)/4$ (negative real pair, negative double root, or conjugate pair), and the simple-root crossing direction $P_z(-1) = 8\lambda/k > 0$, $dz/d\mu|_{\mu=\mu_*} = -k^3/(8\lambda) < 0$ for $\lambda > 0$ (excluding the degenerate $\lambda = 0$ case).
- Added the standalone pure-rational verifier `verification/verify_threshold_cubic.py` (0 floats, 0 asserts, 0 division operators; dual-mode `-I -B` vs `-I -B -O` identical output across `1,006` rational multipliers and exact $\mathbb{Z}[\sqrt{2}]$ boundary arithmetic).
- Updated `paper/main.tex` metadata (`https://www.transoperability.com/`, `https://www.transoperability.org/`, 4 common keywords `B2AGI, Transoperability, Theory of Transoperability, ToT`), `CITATION.cff`, `README.md`, and `RUN_RECORD.md`.

## 1.0.3 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.2.

## 1.0.1 — 2026-12-05
- The paper printed C3 declaration names whose Lean source it declared absent ('Proof.lean and its dependencies are not part of this record'). The source now ships as proof_files/C3/Proof.lean, byte-identical to the file the Lean line ran (SHA-256 fd09776b398aae55...). The sentence at the end of the C3 appendix now points at the shipped path and states the scope: the source is reported for reference, the public Python replay carries the C3 witness, and AltPrmStability.lean carries the cleared integer statements. No claim, grade, number, checker or replay file changed.
