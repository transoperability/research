# The Dual Weight-3 Packing Bound, Krawtchouk Linear Obstructions, and Purely Algebraic Extremal Ceilings for Linear Boolean Networks Through Order Twelve

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25647507](https://doi.org/10.5281/zenodo.25647507) · [All versions: 10.5281/zenodo.25640374](https://doi.org/10.5281/zenodo.25640374) · [Zenodo record](https://zenodo.org/records/25647507)

**Keywords:** Boolean networks, binary linear codes, Krawtchouk polynomials, MacWilliams identity, Delsarte linear programming, fixed points, oriented graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an oriented graph A on n vertices with maximum out-degree Δ⁺(A) ≤ 2, the linear Boolean update rule over 𝔽₂ has fixed-point set Fix (A) = ker_(𝔽₂)(H_(A)), a binary linear code C ⊆ 𝔽₂^(n) of dimension k = log₂|Fix (A)| with d_(min)(C) ≥ 3 and 1 ∉ C. We use the dual weight-3 packing obstruction of in its injective form: asymmetry (absence of digons) injects the n₊ nonzero generator columns of C into the weight-3 codewords of the dual code C^(⟂), forcing A₃(C^(⟂)) ≥ n₊ (the Hall form in gives a V-saturating matching, hence A₃(C^(⟂)) ≥ n; the n₊ form is what the affine certificates below consume). This bound is sharp with zero slack at both extremal jump witnesses F₇ (A₃(C^(⟂)) = 7 = n₊) and E₁₀ (A₃(C^(⟂)) = 10 = n₊). Combining MacWilliams’ identity with any affine majorant K₃(j; n) ≤ βj + α of the degree-3 Krawtchouk polynomial on {3, …, W} yields the closed-form Krawtchouk Linear Obstruction A_3(C^⊥) ≤ (β)/(2) n_+ + (C(n,3) + α(2^k - 1))/(2^k), the degree-3 affine truncation of Delsarte’s linear programming bound. Paired with a codimension-3 refinement of the support rank bound of (extending the codimension-1 and codimension-2 bounds to weight n − 3, with a strict quotient-coset refinement when 3 ∣ (n − 3)), five explicit LP-optimal affine majorants deliver purely algebraic, zero-search certificates eliminating (8, 4), (9, 4), (10, 5), (11, 5), and (12, 6) (the latter providing a second, certificate-based exclusion complementing). In particular, this replaces all earlier computer backtracking at n = 9 and n = 10, proves the second extremal plateau Fix_(max)^(lin)(11) = 16 (k_(max)^(lin)(11) = 4), establishes the strict ceiling Fix_(max)^(lin)(12) ≤ 32 < 2^(⌊12/2⌋) = 64, and proves by exact LP optimality that degree-3 affine obstructions terminate at (12, 5) (optimal gap +3) and (13, 6) (optimal gap +49/4).

Open question. (1) Does k_(max)^(lin)(12) equal 4 (a three-step plateau mirroring n ∈ {7, 8, 9}) or 5? (2) Can higher-degree Krawtchouk polynomials (K₄, K₅ paired with second-moment column-collision bounds on ∑j²A_(j)) or Delsarte LP close the +3 gap at (12, 5) or narrow the asymptotic rate gap between the Fano-extension lower bound 3/7 and the rate-1/2 barrier of [cited in the paper]? (3) For a weight-m codeword with m = n − 3 and 3 ∣ m, the general codimension-3 bound max (3 + ⌊m/4⌋, 2 + m/3) and the strict … Start here. Run python3 -I -S -B -W error on verify_krawtchouk_packing.py in verification/ (plus --negative for NC1), then extend the certificate routine to test quadratic majorants γj² + βj + α at (12, 5, 9).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_dual-weight-3-packing-bound-krawtchouk.pdf](Jung_2026_dual-weight-3-packing-bound-krawtchouk.pdf) | 135,272 | `622704db8479cda682eb756fa841be36fd94d38d0a9841d374af038d639618d8` | [Zenodo](https://zenodo.org/records/25647507/files/Jung_2026_dual-weight-3-packing-bound-krawtchouk.pdf?download=1) |
| dual-weight-3-packing-bound-krawtchouk-reproduction-1.0.2.zip | 155,291 | `528bf5206c96f9f6ab173c6d09fe66ceb011a8b4e41617b1d33ae1c9e68d7fbb` | [Zenodo](https://zenodo.org/records/25647507/files/dual-weight-3-packing-bound-krawtchouk-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `manifest.json`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_krawtchouk_packing.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25647507](https://doi.org/10.5281/zenodo.25647507) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25645206](https://doi.org/10.5281/zenodo.25645206) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25640375](https://doi.org/10.5281/zenodo.25640375) |

## Cite

```bibtex
@misc{jung25640374,
  author = {Jung, Henry Chan},
  title = {The Dual Weight-3 Packing Bound, Krawtchouk Linear Obstructions, and Purely Algebraic Extremal Ceilings for Linear Boolean Networks Through Order Twelve},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25647507}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
