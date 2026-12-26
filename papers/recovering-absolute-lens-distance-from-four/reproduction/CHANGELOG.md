# Changelog

## Version 1.0.1 (December 2026)

Changes following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25543672`):

- **Proof of Proposition 2 (Section 2)**: Refined the boundary statement at the critical ratio $c_2/c_1 = 5$ to note that $f'''(y) = (-15c_1 + 3c_2 y)/(8y^{7/2})$ is strictly negative on the open interval $(0, 1)$ and vanishes only at $y = 1$, while the divided-difference mean-value point on four distinct nodes in $(0, 1]$ lies in the open interval between the smallest and largest node, hence in $(0, 1)$.
- **Verification suite (`verification/verify_finite_annular_distance.py`)**: Added the `PROP2_BOUNDARY_PASS` suite (63 exact rational open-interval checks at $c_2/c_1 = 5$, exact $f'''(1) = 0$ boundary check, and $c_2/c_1 = 51/10$ sign-flip check) and a `--negative` control mode exiting with status `2`.
- **Reference [3] title**: Corrected the title of Ref. [3] (`arXiv:1401.4462`, *Mon. Not. R. Astron. Soc.* 442, 3284--3298, 2014) to *"Dynamical Models of Elliptical Galaxies -- I. Simple Methods"*.
- **Manuscript metadata and disclosures**: Updated page 1 version/DOI line, Table 1, Section 4 verification summary, `Changes from Version 1.0.0`, `Use of AI tools.`, and `Acknowledgments.`.

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25543672`; concept `doi:10.5281/zenodo.25543671`).
