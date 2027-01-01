# Generating Orders and Mutually Independent Linear Rank Inequalities: Explicit Witnesses for Theorems 7.5 and 7.9 of textttarXiv:2507.10709v2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25650249](https://doi.org/10.5281/zenodo.25650249) · [All versions: 10.5281/zenodo.25580672](https://doi.org/10.5281/zenodo.25580672) · [Zenodo record](https://zenodo.org/records/25650249)

**Keywords:** matroid theory, linear rank inequalities, polymatroids, generating orders, Fano matroid, non-Desargues matroid, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bérczi, Gehér, Imolay, Lovász, Padró, and Schwarcz (arXiv:2507.10709v2, Section 8, Open Problem 4, p. 47) ask whether alternative generating orders in the proofs of their Theorems 7.1, 7.5, and 7.9 yield essentially equivalent inequalities or genuinely new linear rank inequalities. We show that different generating orders can produce genuinely new, mutually independent inequalities by exhibiting explicit separating witnesses for Theorems 7.5 and 7.9, while finding no new inequality for Theorem 7.1 inside the enumerated move class. Specifically, we enumerate: (i) for Theorem 7.1 (U_(2, 3), 4 variables), all generating orders on X ∩ Y with at most one partial move and two full-row fills (exact count: 3 bounds; one gives Ingleton’s inequality and the other two collapse identically to three-term sums of Shannon submodularity); (ii) for Theorem 7.5 (F₇, 7 variables), all 21 three-full-row completions from the intermediate state X₆ (exact count: 3 detect F₇⁻ at slack −1, yielding a σ-invariant inequality NF₇ of S₇-orbit size 2,520 that is mutually independent of the paper’s inequality even modulo all 5,040 S₇-permutations and all 128⁴ subset-Ingleton inequalities); and (iii) for Theorem 7.9 (M(K₄), 10 variables), all 327 generating-order bounds across 60 S₃-orbits on X ∪ Y with at most one partial step (adding one of P₁, P₂, P₃, C₁, C₂, C₃, excluding D, to one row and required to force at least one further entry by closure) and three full-row fills (exact count: 2 orbits detect the non-Desargues matroid at slack −1, namely the paper’s five-term bound and a shorter three-term zero-partial bound O₀, mutually independent over all elementary Shannon, atomic Ingleton, and size- ≤ 2 subset-Ingleton inequalities). Whether unrestricted generating orders beyond these move bounds yield further independent inequalities remains open. In a subsequent section, we address separation by genuine 0/1 matroids: for singleton blocks (|B_(i)| = 1) no simple rank-3 matroid separates the pair on 7 variables (and no separation occurs among the 226 simple rank-3 extensions on 10 variables; degenerate cases are not certified here), whereas allowing arbitrary blocks |B_(i)| ≥ 0 via Helgason–Lovász free expansion produces explicit 0/1 matroids M₁ (16 elements, rank 8, where block B₂ is empty) and M₂ (14 elements, rank 6) separating the 7-variable pair in both directions.

Open question. Unrestricted generating orders: Beyond the move bounds enumerated here (≤ 1 partial step for Theorem 7.1; ≤ 1 closure-forcing partial step adding one of P₁, P₂, P₃, C₁, C₂, C₃, excluding D, for Theorem 7.9; three full-row fills from X₆ for Theorem 7.5), how many extreme rays does the full generating-order cone cut off from the 10-variable Ingleton cone for M(K₄)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_generating-orders-mutually-independent-linear-rank.pdf |  | `672267a2aed33fd57b9fa7523d9f31d006f07e9470b14edc517e270c95a55cb9` | [Zenodo](https://zenodo.org/records/25650249/files/Jung_2026_generating-orders-mutually-independent-linear-rank.pdf?download=1) |
| generating-orders-mutually-independent-linear-rank-reproduction-1.0.2.zip |  | `fb608676477093098bbd55a3c0117bede483209536df71a486ea030c90892af9` | [Zenodo](https://zenodo.org/records/25650249/files/generating-orders-mutually-independent-linear-rank-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `main.tex`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_generating_orders.c` (-O0, -O3): `ALL PASS`
- `verify_matroid_separation.c` (-O0, -O3): `ALL_PASS: FLOAT-FREE C99 VERIFIER COMPLETE`
- `verify_generating_orders.py` (-ISB, -ISBO): `ALL PASS`
- `verify_matroid_separation.py` (-ISB, -ISBO): `ALL_PASS: six-zero PYTHON VERIFIER COMPLETE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25650249](https://doi.org/10.5281/zenodo.25650249) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25616413](https://doi.org/10.5281/zenodo.25616413) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25580673](https://doi.org/10.5281/zenodo.25580673) |

## Cite

```bibtex
@misc{jung25580672,
  author = {Jung, Henry Chan},
  title = {Generating Orders and Mutually Independent Linear Rank Inequalities: Explicit Witnesses for Theorems 7.5 and 7.9 of textttarXiv:2507.10709v2},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650249}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
