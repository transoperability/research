# Changelog

## Version 1.0.2 (December 2026)

Post-release review corrections relative to Version 1.0.1 (`doi:10.5281/zenodo.25550993`; concept `doi:10.5281/zenodo.25528016`):

1. **Single-plane non-uniqueness (Theorem 3, Remark 2, Abstract, Introduction):** Removed the unjustified approximation of unconstrained Abel-density modes by rational SPT modes; stated the joint full-rank transversality hypothesis `(DA(0), D(N o Phi)(0))` directly on the rational SPT ansatz space (5) with Hubble-scaled calibration target `A(eta) = (lambda - 1) t_H`, closed the proof via the finite-dimensional implicit function theorem, added the explicit quantitative diffeomorphism condition `sup |eta'| < 1`, and retained Theorem 1 as an independent result with an explicit boundary remark.
2. **Prior-work attribution and scope (Introduction, Section 6, Acknowledgements, References):** Added J. Liesenborgs, S. De Rijcke, H. Dejonghe, and P. Bekaert (2008, *MNRAS* 386(1):307–312) and P. Schneider (2014, *A&A* 568, L2), clearly separating single-deflector rational open-arc rigidity from multi-redshift ring artefacts and two-deflector invariance transformations.
3. **Finite-pair design matrix (Theorem 8(3)):** Defined `(M_11)_{j,m} = H_{k_2}^{(m)}(Y_j)` explicitly via the univariate conic reduction and distinguished linear independence of the 11-parameter family from general degree-78 rigidity.
4. **Proof and archive refinements:** Clarified conditional hypotheses and `p = 3 -> 7` shift in Remark 4, tightened Theorem 1 kernel derivation and constant factor, removed unused pole-modulus text and clarified Zariski density in Theorem 6, added Open Question 4, noted `--negative` CLI mode in Section 6, standardized verbatim `Use of AI tools`, fixed `README.md` escapes, and unified manifest naming (`SHA256SUMS.txt`). The verifier `verification/verify_resolved_arc_spt.py` is byte-identical to Version 1.0.1.

## Version 1.0.1 (December 2026)

- Post-release review corrections relative to Version 1.0.0 (`doi:10.5281/zenodo.25528017`).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25528017`).
