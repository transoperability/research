# Changelog

## Version 1.0.3 (December 2026)

Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25547746`), this revision applies one theorem-statement correction and targeted technical, bibliographic, and packaging fixes while keeping all main theorems, Table 1, Figure 1, and `verify_psymembdrop.py` unchanged:

1. **Theorem 4.1(c) mechanism sentence (after Eq. (12)):** Corrected the parenthetical explanation so that `Sigma_1 + (e+2)` is identified as the hole entering via the `+1` defect bonus `h + 2 = e + 2 in A`, while its mirror `Sigma_1 + (2e+1)` is an ordinary step-2 hit (`2e - 1 in A`), matching Figure 1(b) and the proof of Theorem 4.1(c).
2. **Section 4 Cauchy-Lorentz matrix row dimension & `P_5` example:** Specified the row index range `r = 1, ..., |S_W(V')|` so `L(W; V')` is square on nonempty slices (with Suite 5 instantiating `alpha_r = r + 1` and `beta_j = 1/(j + 2)`), and corrected the `P_5` example box constraint from `v_4 >= 1` to `v_1 = v_2 = v_3 = v_4 = 1`.
3. **Abstract & Bibliography (companion paper attribution and DOIs):** Explicitly attributed the `t(S) = 1` half of the unified classification to the companion symmetric trichotomy paper, and recorded exact published titles with both version and concept DOIs (`10.5281/zenodo.25454696` / concept `25454695`; `10.5281/zenodo.25455521` / concept `25455520`).
4. **Lemma 2.2 credit & Section 5 verifier descriptions:** Credited the classical pseudo-symmetric Apéry-set characterization (Rosales and García-Sánchez, Ch. 4) before Lemma 2.2; aligned Suite 1, 3, and 4 descriptions and `-W error` replay flags in Section 5 with `verify_psymembdrop.py`.
5. **Metadata & integrity synchronization:** Synchronized all file sizes and SHA-256 digests across `README.md`, `RUN_RECORD.md`, and `SHA256SUMS.txt`, added concept DOI `10.5281/zenodo.25456675` to `README.md` and `CITATION.cff`, removed the duplicate DOI line in `README.md`, and cleaned PDF keywords.

## Version 1.0.2 (December 2026)

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25516835`), applied abstract side-condition clarification, `P_e` interval covering fix in Theorem 3.2(c), `Q_m` run-start exclusion in Theorem 3.2(b), Corollary 3.3 scope clarification, Suite 5 Cauchy-Lorentz parameters, and finite-vs-universal verification distinction.

## Version 1.0.1 (December 2026)

- Positive syzygy-box formulation and exact per-dimension census (`doi:10.5281/zenodo.25516835`) over Version 1.0.0 (`doi:10.5281/zenodo.25456676`).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25456676`).
