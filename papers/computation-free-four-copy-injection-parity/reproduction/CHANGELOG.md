# Changelog

## 1.0.0 — December 26, 2026

- Initial release of the computation-free four-copy injection manuscript and verification package for Conjecture 10.3 (first part) of Alanazi, Kalita, Mahanta, and Saikia (arXiv:2611.38934v1), using printed numbering throughout (Theorem 1.7, Conjecture 10.1, Remark 10.2, Conjecture 10.3, Remark 10.4, Proposition 10.5, Remark 10.6, Section 10).
- Credits all five earlier public proofs (Wang, truth-mines, nadeaujonny, Kojima, Gadagkar) in Section 1 and states clearly that the result is already known.
- Includes hand proof of Lemma 1 (sortedness of all image lists), corrected exact values table for all 13 rows (`m = 1..60`), explicit margin-1 attainment at both `m = 1` (`n = 2`) and `m = 4` (`n = 8`), and Bringmann–Jennings-Shaffer attribution for Convention (A).
- Explicitly scopes `lean/parity_four_copy.lean` (axioms `propext`, `Quot.sound`, `Classical.choice`; list-level proofs and kernel DP for `m <= 14`).
- Compiled `paper/parity-four-copy-injection-1.0.0.pdf`: 6 pages A4, 305109 bytes, SHA-256 `370d4afdb0b1cb6904af0c906d39c8fbf56bfac702af5703ef23fc8b8bcc9611` (`pdflatex` 3 passes, 0 errors, 0 warnings, 0 overfull hboxes).
