# Changelog

## Version 1.0.1

- Added Lemma 4.2 (`lem:overlap`), providing a complete interval-overlap proof of the base and doubled runner-up gaps (`Delta_{m0} = 2q + 4` and `Delta_{2m0} = 2q + 5`) for all `q >= 1`, `K >= 0`, identifying the exact runner-up center(s).
- Expanded Step 3 of Theorem 4.3 (`thm:odd-realization`) with explicit height-1/2/3 reducibility and maximality criteria, a complete region-by-region `|E|` and `|T|` count table (`tab:et-count`) summing algebraically to `t(S) - e(S)` and `K`-lifting, and added `q = 6` instances to Table 3 (`tab:families-AB`).
- Closed the four small pairs `(m1, n2) in {(1,0), (1,1), (2,0), (3,0)}` in Subcase 2a of Theorem 3.2 (`thm:kfold-ceiling`), clarified the bucket subtraction in Subcase 2b (`d = 5`), and made the `C_0 not in Ap(S, m0)` and `b in Ap(S, m0)` steps explicit.
- Clarified prior dependencies and open non-multiple status in the Abstract and added greedy-extension existence justification for Sidon sets `B_q` in Definition 4.1.
- Upgraded `verify_kfoldquad.py` with strict CLI flag validation (unknown flags exit `2`), exact region-by-region table verification, exact runner-up center verification, and `q = 6` certification under `--full`.
- Bundled a byte-identical copy of the compiled PDF inside the reproduction archive and removed the placeholder version DOI line on page 1.

## Version 1.0.0

- Initial release (`doi:10.5281/zenodo.25523710`).
