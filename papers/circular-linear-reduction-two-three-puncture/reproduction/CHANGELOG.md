# Changelog

## Version 1.0.3 — December 25, 2026
Post-release review revision of Version 1.0.2 (`10.5281/zenodo.25602334`):
- Open Questions (`s >= 4`, CRITICAL): replaced the erroneous `2`-subcube vs. non-coplanar example (both give `RL = 1`) with the exact star counterexample `P = {000,100,010,001}` giving `RL = 7/8` at `n = 3` (`8` of `70` four-puncture sets give `7/8`, `62` give `1`; all `1,820` at `n = 4` give `7/4`), and relaxed `"exact minimum n_0(s)"` to whether a threshold `n_0(s)` exists.
- Bibliography (CRITICAL): corrected Filmus et al. (COLT 2023) page range from `PMLR 195:1--64` to `PMLR 195:773--836` (`arXiv:2302.13849`).
- Section 1 & Remark 1: added the induction/tree-halving equivalence sketch matching the weighted recursion at `p = 1/2` to Filmus et al.'s shattered-tree definition, and clarified that `RL_p` (`p != 1/2`) is introduced here.
- Section 3: clarified the `s = 0` (`n >= 0`) and `s = 1` (`n >= 1`, including `n = 1` singleton `0 = 1/2 - 2^{-1}`) base cases and inductive step (`n >= 2` for `s = 1`).
- Abstract: clarified Daga and Ramu's exact deterministic interval dimensions (and exact randomized threshold dimension).
- `verification/verify.py`: added `import sys` to reject unexpected CLI arguments with a non-zero exit code, and extended `verify_p_biased_circular()` from `j = 1` to `j in (1, 2)` (`p_circ=14` -> `p_circ=28`). Updated Section 4, `README.md`, `RUN_RECORD.md`, and `Open Questions` (`Start here.` now cites `j >= 3`).
- Header & Metadata: removed `\nolinkurl`, updated author block to display both `www.transoperability.com` and `www.transoperability.org`, removed the v1.0.2 DOI from the v1.0.3 candidate header (listing v1.0.2 as a previous public version), and kept `pdfkeywords` strictly topical.
- `witnesses/circular_puncture_witnesses.json` remains byte-identical to Version 1.0.2.

## Version 1.0.2 — December 23, 2026
Post-release review revision of Version 1.0.1 (`10.5281/zenodo.25548457`):
- Section 1 (Remark 1) and Proof of Theorem 1(2): proved monotonicity under inclusion for the weighted recursion $F_p$, showing the branch-maximum terms are redundant ($\mathrm{RL}_p = F_p$), noted equivalence with Filmus et al.'s shattered-tree definition (`arXiv:2302.13849`) at $p = 1/2$ and that $\mathrm{RL}_p$ for $p \neq 1/2$ is introduced by this recursion, and replaced the flawed parenthetical at the end of Theorem 1(2).
- Section 1: added explicit definitions of `U_j(m)` (including `U_j(0)` as the singleton containing the empty string), *admissible* queries, and *optimal* queries.
- Abstract: updated opening attribution sentence citing Filmus et al., Daga and Ramu, and the author's single-puncture law.
- Section 3: added inline inductive proof of the $s = 0$ and $s = 1$ hypercube laws (`RL({0,1}^n) = n/2` and `RL({0,1}^n \ {w}) = n/2 - 2^{-n}`).
- Section 4: clarified `p_circ=14` verifier scope (`j = 1` and `p in {1/3, 2/3}`; `j >= 2` in the `p`-biased case is not checked), added justification for the 3-puncture isomorphism signature (`a_0` and sorted pairwise Hamming distances), and noted that the 2 negative controls are built in.
- Added 4-part `Open Questions` section (`Settled.`, `Open.`, `Decisive step.`, `Start here.`).
- Bibliography: corrected `\bibitem{daga2026}` to M. Daga and S. P. Ramu (`arXiv:2611.28727`, 2026) and expanded `\bibitem{filmus2023}` with `PMLR 195:773--836, arXiv:2302.13849`.
- Metadata and header cleanup: added `https://www.transoperability.org/` on page 1, cleaned `pdfkeywords`, and updated `CITATION.cff` (`version: "1.0.2"`, placeholder `doi: "10.5281/zenodo.25602334"`, added Filmus et al. and Daga--Ramu references).
- `verification/verify.py` and `witnesses/circular_puncture_witnesses.json` remain byte-identical to Version 1.0.1.

## Version 1.0.1 — 23 December 2026
Post-release review corrections:
- Section 1, eq. (1) and (2): switched from the minimization recursion to the standard maximization recursion for `RL(H)` and `RL_p(H)` (with branch-maximum terms).
- Abstract, Theorem 4, and Section 3: replaced the three-puncture subcube dichotomy with the universal law `RL({0,1}^n \ P) = n/2 - 3*2^{-n}` for all `n >= 3` and `|P| = 3` (`0` at `n = 2`), with coordinate optimality specified for `d >= 3`, `n = 3 (d = 2)`, and `n >= 4 (d = 2)`.
- Table 1 and Corollary 2: updated `RL(U_1(m-1))` and `RL(C_1(m))` for `m = 5, 6, 7` (`27/16, 63/32, 139/64` and `35/16, 79/32, 171/64`), dropped the unproved `"greedy"` label in Corollary 2, and added a direct proof.
- Theorem 3 and its base case: fixed the `n = 2, d_H(u,v) = 1` boundary where only the differing coordinate is admissible.
- Updated `verification/verify.py` (max recursion, coordinate-optimality checks, `n = 3, d = 2` negative control) and `witnesses/circular_puncture_witnesses.json`.
- Metadata & house cleanup: updated author block, verbatim AI disclosure, `CITATION.cff` (`type: article`, removed `date-released`, aligned reference title for `10.5281/zenodo.24984712`), and Acknowledgements.

## Version 1.0.0
- Initial complete release of *Circular-to-Linear Reduction and the Two- and Three-Puncture Hypercube Hierarchy in Randomized Littlestone Learning*.
