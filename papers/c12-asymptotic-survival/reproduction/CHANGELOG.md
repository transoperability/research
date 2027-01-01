# Changelog

## 1.0.10 (2027-01-01)

- **Title readability (`1.0.10`)**: Shortened the manuscript title, PDF metadata title, `CITATION.cff`, `README.md`, and `RUN_RECORD.md` title to `Morse-perfect Laplacian eigenmodes on stiff 12-layer twisted torus bundles` (9 words, no list joins or inline formulas). No mathematical statements, proofs, witnesses, or verifier code changed.
Post-release review revision over public version `1.0.9` (`10.5281/zenodo.25846361`):

- **Build record consistency**: Recorded solely the `pdfLaTeX` candidate bytes and SHA-256 in `RUN_RECORD.md` and `README.md`, avoiding any hash/engine ambiguity with separately re-typeset release PDFs.
- **Version lineage (`CITATION.cff`)**: Added `1.0.9` (`10.5281/zenodo.25846361`) as previous public version and `1.0.8` (`10.5281/zenodo.25832604`) as prior public version, retaining `1.0.7`..`1.0.0`.
- **Rayleigh quotient table (`README.md`)**: Added the `## Rayleigh quotient table` section tabulating exact Rayleigh quotients `mu` and certified brackets `[lo, hi]` for all 27 witnesses, and linked to it from Section 3.
- **Wording and notation polish**: Clarified oriented-face sign agreement in the Section 1 field-independence argument; added `"cubical lower-link"` qualifier in the abstract; added `gamma_0 = floor(min(mu - lo, hi - mu))` to the Table 1 caption; added `"counts per grid in brackets"` in Theorem 1. MSC 2020 code `57Q70` verified (`msc2020.org`: *Discrete Morse theory and related ideas in manifold topology*).

## 1.0.9-rc1 (2027-01-01)
Repairs addressing field-independence proof, build-record separation, interval notation, qualifiers, and verifier sensitivity coverage over v1.0.8 (`10.5281/zenodo.25832604`):
- **Field-independence justification (Section 1):** Replaced the torsion-free octahedron $H_1$ remark with the exact Euler-characteristic argument ($b_2(K)=0$ for every proper subcomplex of the octahedron boundary, so $b_1(K)=b_0(K)-\chi(K)$ over every field; empty/full links counted separately).
- **Build record (`RUN_RECORD.md`):** Separated candidate `pdfLaTeX` (3 passes) hash from any future `Tectonic/XeTeX` release re-typesetting so one hash never refers to two engines.
- **Definition sensitivity in verifier (`evidence/verify.py`):** Added `axis_induced_morse_3d_c12` confirming `(1,3,3,1)` on all 12 `untwisted` witnesses and `(1,1,1,1)` on all 15 twisted witnesses (`AXIS_SENSITIVITY=PASS`, both `v` and `-v`, zero floats/divisions/asserts).
- **Lemma 1 & Tables 1–2 clarity:** Updated Lemma 1 interval hypothesis to `[\ell, h)`, added the `cubical lower-link` qualifier in Theorem 1 and Tables 1–2 captions, clarified Table 1's `Min d_min (gamma_0)` pairing, added the symmetry remark after Lemma 1 proof, and added MSC 2020 codes (`57Q70, 05C50, 55U10`).

# Changelog

## 1.0.8 (2026-12-31)

Post-release review revision over version 1.0.7 (`doi:10.5281/zenodo.25825119`; witnesses unchanged):

- **Lemma 1 (`min_edge_diff_c12` neighbour graph)**: Clarified the definition of $E$ in Lemma 1 as the set of all unordered pairs $\{a,b\}$ where $b$ is reached from $a$ by one of the $26$ offsets in $\{-1,0,1\}^3\setminus\{(0,0,0)\}$ followed by the seam gluing (replacing the $13$-direction phrasing).
- **`evidence/verify.py` (`min_edge_diff_c12`)**: Updated `dirs` to iterate over all $26$ nonzero offsets in `(-1, 0, 1)^3` instead of $13$ half-space directions, so seam-glued pairs that are not symmetric under negation under `point_inv` are all checked directly. Full dual-mode replay confirms `OVERALL=PASS` with byte-identical output (`2744` bytes, SHA-256 `b049219ec0b6a90768120373c3c1df5fac6f2ba1f4bee78fde8bffed7f155b2d`); all 27 certified `d_min` values, margins, and profiles are unchanged.
- **Metadata**: Bumped version to `1.0.8` (December 31, 2026), moved v1.0.7 (`doi:10.5281/zenodo.25825119`) to Previous public version, omitted unminted `1.0.8` own-version DOI and top-level `doi:` key in `CITATION.cff`, removed trailing slash in author URL in LaTeX source, and refreshed `README.md`, `RUN_RECORD.md`, and root-relative `SHA256SUMS` from shipped bytes (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.7 (2026-12-31)

Prose-only post-release review revision over version 1.0.6 (`doi:10.5281/zenodo.25817229`; theorems, witnesses, and verification scripts unchanged):

- **Sect. 3, Untwisted invariance (post-release review)**: Replaced `"Hence the untwisted profile remains $[4,4,4]$ certified modes per grid"` with `"Consistently with this picture, the certified untwisted profile is $[4,4,4]$ modes per grid"`, separating the spectral-gap heuristic from the 27-witness certificate.
- **Metadata**: Bumped version to `1.0.7` (December 31, 2026), moved v1.0.6 (`doi:10.5281/zenodo.25817229`) to Previous public version, omitted unminted `1.0.7` own-version DOI and top-level `doi:` key in `CITATION.cff`, and refreshed `README.md`, `RUN_RECORD.md`, and root-relative `SHA256SUMS` from shipped bytes.

## 1.0.6 (2026-12-31)

Revisions addressing post-release review findings on version 1.0.5 (`doi:10.5281/zenodo.25793221`):

- **Fixed `README.md` Davis–Kahan formula**: Removed the stray `- 80` from `log10(gamma_0^2 d_min^2 ||v||^4 / (8 ||r_sc||^2))` in the header line above the 27-row witness table (all 27 table values already matched the formula without `- 80`).
- **Added DOI for Banchoff (1967)**: Added `doi:10.4310/jdg/1214428092` to `\bibitem{Banchoff1967}`.
- **Metadata**: Bumped version to `1.0.6` (December 31, 2026), moved v1.0.5 (`doi:10.5281/zenodo.25793221`) to Previous versions, omitted unminted `1.0.6` own-version DOI, and kept zero top-level `doi:` key in `CITATION.cff`. `evidence/verify.py` and `witnesses/c12_asymptotic_wz1e8_witnesses.json` are unchanged.

## Version 1.0.5 (December 30, 2026)

- **Metadata synchronization (Must-fix 1):** Regenerated `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `SHA256SUMS` programmatically from the exact final packaged bytes of `c12-asymptotic-survival-1.0.5.pdf` and `c12-asymptotic-survival-1.0.5.tex`, removing the prior candidate/Tectonic build mismatch.
- **Title qualifier (Recommended 1):** Added "Cubical Lower-Link" to the title and `pdftitle` (`Certified 3D Cubical Lower-Link Morse-Perfect Modes on T_{m,k} x_sigma C_{12}`) so the title reflects the exact lower-link count definition of Section 1.
- **All-27 witness Rayleigh quotient table (Recommended 2):** Computed and tabulated the exact Rayleigh quotient `mu`, certified bracket `[lo, hi]`, `gamma_0`, `d_min`, and `log10(DK)` for all 27 certified witnesses in `README.md`, and cross-referenced that table from Section 3.
- **House metadata alignment:** Updated cover date to December 30, 2026, removed the trailing slash from `https://www.transoperability.com` in the author `href`, moved `1.0.4` (`10.5281/zenodo.25765337`) to Previous public version, and omitted the unminted `1.0.5` own-version DOI and top-level `doi:` key in `CITATION.cff`.

## Version 1.0.4 (December 29, 2026)

Addressing post-release review findings on Version 1.0.3 (`10.5281/zenodo.25721333`):

- **Metadata synchronization (Must-fix 1):** Synchronized `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `SHA256SUMS` programmatically to the exact compiled A4 PDF and LaTeX source byte counts and SHA-256 digests; removed stale candidate-build numbers from `README.md`.
- **Field independence & torsion excess (Section 1 & Definition sensitivity):** Added exact proof note that cubical lower-link counts are field-independent (each lower link is a subcomplex of the octahedron boundary, whose `H_1` is torsion-free) and that for `point_inv` the Wang sequence yields `H_1 = Z + (Z/2)^2`, `H_2 = H_3 = Z`, so the `(0,2,2,0)` gap between `F_2` Betti `(1,3,3,1)` and rational Betti `(1,1,1,1)` is torsion rather than a count difference. Distinguished this from `half_twist`, where the Betti vector is `(1,3,3,1)` over every field.
- **Resurgence qualification & grammar (Closing Remarks):** Clarified that the `10^6 -> 10^8` comparison contrasts unarchived reported counts with certified lower bounds, and corrected `values ... shows` to `values ... show`.
- **Rayleigh quotient annotation (Section 3):** Annotated `(7,4)` `point_inv` mode `j=2` with its exact Rayleigh quotient (`mu ≈ 20291`, integer floor `20290`) inside its certified bracket `[15851, 24729]`.
- **Author & version metadata hygiene:** Updated cover date to December 29, 2026, removed trailing slash on `https://www.transoperability.com`, moved `1.0.3` (`10.5281/zenodo.25721333`) to Previous public version, and omitted the unminted own-version DOI.

## Version 1.0.3 (December 28, 2026)

- Flat archive layout and checksum alignment, lower-link definition correction (`at or below v_u`), Table 1 caption and Closing Remarks sequence clarification.

## Version 1.0.2 (December 26, 2026)

- Renamed counts to cubical lower-link counts, added Robins–Wood–Sheppard citation, defined `P(sigma)`, hardened `evidence/verify.py` CLI (`--negative` exit 1, unknown args exit 2), added DK margin column and definition sensitivity paragraph.

## Version 1.0.1 (December 2026)

- Prior version (`10.5281/zenodo.25619097`).

## Version 1.0.0 (December 2026)

- Initial public version (`10.5281/zenodo.25614117`).
