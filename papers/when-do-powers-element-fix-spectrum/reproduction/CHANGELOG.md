# Changelog

## Version 1.0.0 (December 26, 2026)

- Initial version presenting:
  - Theorem 1 and Corollary 1.1: equivalence between the Lyubich train property and Engel weight-zero ideal for finite-dimensional principal train algebras over an infinite field of characteristic != 2 (including characteristic 3 and without idempotent hypotheses).
  - Corollary 1.2: rank-by-rank equivalence between Question 9.1 of Piontkovski and Zitan (arXiv:2612.40168v1) and the Engel problem for finite-dimensional commutative right-nilalgebras.
  - Corollary 1.3: affirmative answer to Question 9.1 in rank <= 4 (characteristic != 2, 3; via Gutiérrez Fernández 2008) and dimension <= 5 (via arXiv:2612.40145v1, Theorem C).
  - Theorem 2: explicit polynomial-map characterization of weight-one idempotents for multiple plenary train roots in characteristic 0.
  - Theorem 3 and Proposition 3.1: iteration-degree bounds in terms of plenary rank (and dim A for genetic algebras) with sharpness families in every dimension.
  - Supporting exact-rational verifier (`verification/verify_train_algebras.py`) converted to avoid `assert` statements for dual-mode (`-I -B` / `-I -B -O`) byte-identical execution.
