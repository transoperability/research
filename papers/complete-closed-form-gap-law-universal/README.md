# Complete Closed-Form Gap Law via Universal Box Coverage for Arbitrary Coprime Pairs (a, b) x (r, s)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25419277](https://doi.org/10.5281/zenodo.25419277) · [All versions: 10.5281/zenodo.25419276](https://doi.org/10.5281/zenodo.25419276) · [Zenodo record](https://zenodo.org/records/25419277)

**Keywords:** Frobenius problem, Apery set, Sylvester duality, optimality gap, box coverage, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

In multi-representation Apéry envelope minimization for a numerical semigroup S = ⟨a₀, …, a_(k − 1)⟩ with fixed pivot p ∈ {0, …, k − 1}, the forced coordinatewise lower bound M_(lb)^((p)) satisfies M_(lb)^((p)) ≤ M_(env)^((p, *)). Earlier work proved that for any coprime pair 2 ≤ a < b with Frobenius number F = ab − a − b, the triple ⟨x, a, b⟩ at pivot p = 0 achieves gap_(a, b)(x) = x − ab for x ≥ 2ab − a − b + 1 and gap_(a, b)(x) = 0 ⇔ x = ab on [ab, ∞), leaving open the intermediate band ab < x ≤ 2ab − a − b. Here we close the entire half-line [ab, ∞) in a single formula: gap_(a, b)(x) = min {t ∈ ⟨a, b⟩: t − (x − ab) ∈ ⟨a, b⟩}, with every representation (δ_(a), δ_(b)) ∈ ℤ_(≥ 0)² of t^(*) generating an optimal covering box [0, b − 1 + δ_(a)] × [0, a − 1 + δ_(b)]. The proof hinges on a universal five-line Box-Coverage Lemma showing that every u ∈ ⟨a, b⟩ with 0 ≤ u ≤ M − F − 1 lies in [0, M_(a)]a + [0, M_(b)]b. Lifting to {a, b} × {r, s} yields a complete closed-form gap formula for all coprime r, s ≥ ab. A pure-integer dual-mode verifier checks 39 assertions covering the full intermediate bands of five base pairs and an intermediate-band product grid with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_complete-closed-form-gap-law-universal.pdf |  | `e64fa51d0b9afedec3a0d8fc5e21df6b5b84546cca6e2166ef75ea016efe6ae8` | [Zenodo](https://zenodo.org/records/25419277/files/Jung_2026_complete-closed-form-gap-law-universal.pdf?download=1) |
| complete-closed-form-gap-law-universal-reproduction-1.0.0.zip |  | `5fa50d9d766a7f3fb16e93df12cae2b74d93805aa73b85ffa0dabb22fd9d41bf` | [Zenodo](https://zenodo.org/records/25419277/files/complete-closed-form-gap-law-universal-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq39.py` (-ISB, -ISBO): `SUMMARY PASSED=39 FAILED=0 LEMMA_CHECKS=4 BAND_CHECKS=31 GRID_CHECKS=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25419277](https://doi.org/10.5281/zenodo.25419277) |

## Cite

```bibtex
@misc{jung25419276,
  author = {Jung, Henry Chan},
  title = {Complete Closed-Form Gap Law via Universal Box Coverage for Arbitrary Coprime Pairs (a, b) x (r, s)},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25419277}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
