# Weak and ordinary Pareto optimality under EF1 on six goods

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-26 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25650193](https://doi.org/10.5281/zenodo.25650193) · [All versions: 10.5281/zenodo.24705146](https://doi.org/10.5281/zenodo.24705146) · [Zenodo record](https://zenodo.org/records/25650193) · [한국어](README_KO.md)

**Keywords:** fair division, submodular valuations, EF1, Pareto optimality, weak Pareto optimality, valuation ties, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

At Chandramouleeswaran and Nimbhorkar’s six-good threshold for two agents, we give two monotone submodular valuations on classes of sizes 1, 2, 3, with integer values from 0 to 10. Of the 64 allocations, 23 are envy-free up to one good (EF1), and among these 17 are weakly Pareto optimal and none is Pareto optimal. The enumeration groups splits by their received values, and a Python program checks both valuations on all subsets and compares each EF1 allocation with every allocation. Chandramouleeswaran and Nimbhorkar guarantee EF1 with Pareto optimality through five goods. A vanishing perturbation of Teh’s theorem gives EF1 with weak Pareto optimality through seven goods, and Mackenzie and Suzuki’s eight-good construction makes that bound tight. We further separate the roles of goods count and valuation ties at both the allocation and existence levels: individual EF1 allocations already separate weak from ordinary Pareto optimality at one good via a zero-marginal-gain tie and at two goods under strictly increasing valuations via a cross-bundle tie, whereas injective valuations collapse the two notions everywhere; at the existence level, the six- and seven-good separation requires zero-marginal-gain ties and vanishes under exact cardinality perturbation, while the eight-good incompatibility persists under an exact injective binary-weight perturbation with no ties of any kind (and extends to every m > 8 by a dummy-good lemma). Thirteen two-class systems on four to seven goods are encoded as exact Farkas-dual and Boolean refutations, stated conditionally in the appendix; exact refutations for the unrestricted five-good Pareto system and the unrestricted six- and seven-good weak Pareto systems remain open as computational certificates, although the corresponding existence guarantees are known.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ethos-lex-submodular-ef1-po-minimal.pdf](Jung_2026_ethos-lex-submodular-ef1-po-minimal.pdf) | 133,749 | `c35cb220a94cc7b65a42bdcabe4b631f875ea8a7426821a83ee1ceb301accc31` | [Zenodo](https://zenodo.org/records/25650193/files/Jung_2026_ethos-lex-submodular-ef1-po-minimal.pdf?download=1) |
| ethos-lex-submodular-ef1-po-minimal-reproduction-1.0.5.zip | 236,374 | `62713c83a67abd267ccdbcb826376018ebc0cd3c4d31e1418f43a154f70c5e20` | [Zenodo](https://zenodo.org/records/25650193/files/ethos-lex-submodular-ef1-po-minimal-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_submod_ef1_po.py` (-ISB, -ISBO): `ALL SUBMODULAR EF1+PO CHECKS PASSED (-O IMMUNE): witnesses=4/4(m6_123_EF1=23,surv_under_wPO=17) farkas_refutations=13/13`
- `verify_ties_and_goods.py` (-ISB, -ISBO): `ALL TIES AND GOODS-COUNT CHECKS PASSED (-O IMMUNE): checks=19/19 m1_sep=(2,2,1) m2_strict_sep=(2,2,1) m3_strict_ext=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25650193](https://doi.org/10.5281/zenodo.25650193) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25615505](https://doi.org/10.5281/zenodo.25615505) |
| 1.0.3 | 2026-12-22 | [10.5281/zenodo.25531564](https://doi.org/10.5281/zenodo.25531564) |

## Cite

```bibtex
@misc{jung24705146,
  author = {Jung, Henry Chan},
  title = {Weak and ordinary Pareto optimality under EF1 on six goods},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650193}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
