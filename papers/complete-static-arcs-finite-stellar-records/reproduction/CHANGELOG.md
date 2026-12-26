# Changelog

## Version 1.0.3 (December 2026)

Post-release review corrections relative to Version 1.0.2 (`doi:10.5281/zenodo.25614292`; concept `doi:10.5281/zenodo.25528016`):

1. **Distinct image-pair hypothesis (Theorem 8(2) and Abstract):** Explicitly stated that the `d` constraints on each conic `C_{k_1}, C_{k_2}` are realized by `d` distinct image pairs `(s_j, t_j)` with `s_j != t_j` and distinct pair products `Y_j = s_j t_j`, invoking `H(s_j, t_j) = Q(s_j) Q(t_j) (D(s_j) - D(t_j)) / (s_j - t_j)` to deduce `H_{k_1} = 0` and `H_{k_2} = 0`.
2. **Multi-redshift prior-work attribution (Introduction, Section 6, Open Question 1, Acknowledgements, References):** Added J. Liesenborgs and S. De Rijcke (2012, *MNRAS* 425(3):1772–1780, `doi:10.1111/j.1365-2966.2012.21751.x`, `arXiv:1207.4692`) alongside Liesenborgs et al. (2008) and Schneider (2014), noting that general multi-source MSD ring constructions rescale any number of sources by distinct factors while altering the projected density at the image locations, outside single-deflector rational open-arc rigidity.
3. **Proof and domain precision (Theorems 1 and 3):** Fixed `q >= 3` and `A > 0`, defined `Phi : eta_U -> Phi_0 + delta Phi_U in C^m([0, 1])`, specified the domain of `A`, and stated the finite degree-bound quantifier `deg U <= N_0` in Theorem 3; inserted the explicit Abel kernel differentiation identity in Theorem 1 and the vanishing Eddington boundary-term note at `u = 1` (`p > 1`) in Theorem 3.
4. **Certification note, CLI hygiene, and archive consistency:** Added the finite-pair certification procedure note in Section 6, added strict unknown-CLI-argument rejection (exit `2`) to `verification/verify_resolved_arc_spt.py` (preserving byte-identical stdout), removed non-subject tokens from PDF keywords, standardized the archive manifest filename as `SHA256SUMS.txt` (verified with `sha256sum -c SHA256SUMS.txt`), and recorded exact built PDF metadata in `RUN_RECORD.md`.

## Version 1.0.2 (December 2026)

Post-release review corrections relative to Version 1.0.1 (`doi:10.5281/zenodo.25550993`; concept `doi:10.5281/zenodo.25528016`):

1. **Single-plane non-uniqueness (Theorem 3, Remark 2, Abstract, Introduction):** Removed the unjustified approximation of unconstrained Abel-density modes by rational SPT modes; stated the joint full-rank transversality hypothesis `(DA(0), D(N o Phi)(0))` directly on the rational SPT ansatz space (5) with Hubble-scaled calibration target `A(eta) = (lambda - 1) t_H`, closed the proof via the finite-dimensional implicit function theorem, added the explicit quantitative diffeomorphism condition `sup |eta'| < 1`, and retained Theorem 1 as an independent result with an explicit boundary remark.
2. **Prior-work attribution and scope (Introduction, Section 6, Acknowledgements, References):** Added J. Liesenborgs, S. De Rijcke, H. Dejonghe, and P. Bekaert (2008, *MNRAS* 386(1):307–312) and P. Schneider (2014, *A&A* 568, L2), clearly separating single-deflector rational open-arc rigidity from multi-redshift ring artefacts and two-deflector invariance transformations.
3. **Finite-pair design matrix (Theorem 8(3)):** Defined `(M_11)_{j,m} = H_{k_2}^{(m)}(Y_j)` explicitly via the univariate conic reduction and distinguished linear independence of the 11-parameter family from general degree-78 rigidity.
4. **Proof and archive refinements:** Clarified conditional hypotheses and `p = 3 -> 7` shift in Remark 4, tightened Theorem 1 kernel derivation and constant factor, removed unused pole-modulus text and clarified Zariski density in Theorem 6, added Open Question 4, noted `--negative` CLI mode in Section 6, and standardized verbatim `Use of AI tools`.

## Version 1.0.1 (December 2026)

- Post-release review corrections relative to Version 1.0.0 (`doi:10.5281/zenodo.25528017`).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25528017`).
