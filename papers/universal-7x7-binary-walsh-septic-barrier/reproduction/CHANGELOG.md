# Changelog

## [1.0.1] - 2027-01-01
- `paper/main.tex`: corrected concept record link (`doi:10.5281/zenodo.24902505` -> `doi:10.5281/zenodo.25421686`) and standardized the 4-line author block (`Henry Chan Jung` / `B2AGI · TRANSOPERABILITY` / `ORCID 0009-0007-6512-3326` / `www.transoperability.com`).
- `paper/main.tex` (Abstract, Section 1, Section 4): reclassified the $300{,}000$-trial / $35$-quintic count as exploratory context whose protocol and logs are not part of this archive, stated that (Q2) remains open, and clarified "all $55$ canonical extension pairs $\{\alpha,\beta\}$".
- `paper/main.tex` (Section 1, Section 2, Proofs): defined *pure-$\mathbb{Z}$*, noted the $P_{A,B}=P_{B,A}$ symmetry, expanded the $\mathrm{GL}_n(\mathbb{F}_2)$ duality reduction and $S_4$-orbit sizes (`12, 12, 3, 12, 6, 6, 4`), and wrote out the Dedekind discriminant/transposition/$5$-cycle step for $\mathrm{Gal}\cong S_5$.
- `paper/main.tex` (References): added Zenodo DOI `10.5281/zenodo.25633348` (concept `10.5281/zenodo.25317789`) for `JungUniv7` and marked `JungSextic` as unpublished preprint (no public record or DOI assigned).
- `README.md`, `CITATION.cff`: aligned manuscript title with `paper/main.tex`, updated version to `1.0.1` and release date to `2027-01-01`.

## [1.0.0] - 2026-12-17
- Exhausted all $7$ $S_4$-orbits of rank-$4$ $7\times 7$ binary Walsh pairs in $\mathbb{F}_2^4$ ($35{,}035$ pairs, $33$ distinct polynomials, $0$ irreducible septics), proving $n=5$ is the exact minimum ambient dimension for $7\times 7$ binary $S_7$ releases.
- Certified pure-$\mathbb{Z}$ $S_5$ quintic witnesses across $\mathbb{F}_5^2$, $\mathbb{F}_5^3$, and $\mathbb{F}_5^4$ with Dedekind factorization patterns $(5)$ and $(2,3)$, plus a negative projection control $\mathbb{F}_5^4 \to \mathbb{F}_5^1$.
- Verified `evidence/verify.py` under dual-mode `python3 -I -B` / `python3 -I -B -O` (0-byte diff).
- Compiled `paper/main.pdf` via 3-pass `pdflatex`.
