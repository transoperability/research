# Exact deletion losses and peak-pit replacements in small Condorcet domains

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25724553](https://doi.org/10.5281/zenodo.25724553) · [All versions: 10.5281/zenodo.25026698](https://doi.org/10.5281/zenodo.25026698) · [Zenodo record](https://zenodo.org/records/25724553)

**Keywords:** Condorcet domains, never-conditions, peak-pit domains, deletion of alternatives, majority closure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Karpov, Markström, Riis and Zhou improve the largest known Condorcet domains for 9 ≤ n ≤ 20 and obtain the largest known domains for 21 ≤ n ≤ 25 by a separate construction, and the best asymptotic lower bound for the maximum size to Ω(2.198139^(n)), while that maximum itself is known exactly only for n ≤ 8. Their search develops domains on more alternatives out of domains on fewer, so its building blocks are the full intersections, the domains cut out by one never-condition on each triple. We establish exact deletion and replacement counts for them on any number of alternatives n. First, for every nonempty set 𝒟 of linear orders on n alternatives and every alternative v, the carrier edges of comparison blocks whose kernel contains v inject into the consecutive pairs of the (X {v})-fibres of 𝒟, giving ∑_(B: v ∈ L(B))|E_(B)| ≤ loss (v); whenever 𝒟 is majority-closed—in particular, for every full intersection on any n ≥ 3—the map is a bijection and loss (v) = ∑_(B: v ∈ L(B))|E_(B)| holds identically (). A three-order non-majority-closed Condorcet domain on four alternatives shows that majority closure is necessary. Second, for every copious full intersection with a unique never-middle link xNM on t = {x, y, z}, we prove for all n ≥ 3 the full deletion profile () together with consecutiveness of t, the product equality |E_(B)| = 2|O_(B)|, and the outer-part bound |O_(B)| = |E_(B)|/2 ≤ min (a₁, a₂, b₁, b₂) for B = {xy, xz} (), settling three open items from version 1.0.1. Third, six fibre counts a₁, a₂, b₁, b₂, c₁, c₂ determine for all n the sizes of the six peak-pit replacements of xNM (Proposition)—and indeed of any chosen never-condition σ on t upon replacing N by |𝒟^(′)|−c₁ − c₂ (Corollary), with a copious five-alternative witness of 16 orders whose six peak-pit replacements all drop to 14 or 15. Two pure-integer replay scripts verify all exhaustive cases for n ∈ {3, 4}, seven explicit domains on 5 ≤ n ≤ 7 (including 𝒟₁₀₀ and 𝒟₉₇ on n = 7), the 32-case four-alternative lemma behind, and the sharpness counterexample. Keywords: Condorcet domains, never-conditions, peak-pit domains, deletion of alternatives, majority closure, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. Can a copious full intersection on n ≥ 5 alternatives possess a comparison block B whose graph (S_(B), B) is disconnected (for example, two disjoint pairs {ab, cd} inducing the same two-partition)? Note that any such block has empty kernel L(B) = ∅ and therefore does not affect Theorem (in the paper) or Theorem (in the paper).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ethos-lex-condorcet-carrier-uncrossing-reproduction-1.0.3.zip |  | `fe5a49c1884bf39762afec354f91d98aa587464ad44d130de674b7c5c5f16eeb` | [Zenodo](https://zenodo.org/records/25724553/files/ethos-lex-condorcet-carrier-uncrossing-reproduction-1.0.3.zip?download=1) |
| Jung_2026_ethos-lex-condorcet-carrier-uncrossing.pdf |  | `74b13c83e6064640a7bbc7a4489f373406a582f04d89214bf87c7751261c9d6b` | [Zenodo](https://zenodo.org/records/25724553/files/Jung_2026_ethos-lex-condorcet-carrier-uncrossing.pdf?download=1) |

## Machine check before release

- `verify_all_n_deletion_theorem.py` (-ISB, -ISBO): `OVERALL PASS                     : True`
- `verify_h9_unrestricted_bridge.py` (-ISB, -ISBO): `OVERALL PASS                     : True`
- `verify_two_exterior.py` (-ISB, -ISBO): `OVERALL PASS                      : True`
- `verify_v14_carrier_uncrossing.py` (-ISB, -ISBO): `OVERALL PASS                     : True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25724553](https://doi.org/10.5281/zenodo.25724553) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678437](https://doi.org/10.5281/zenodo.25678437) |
| 1.0.1 | 2026-12-12 | [10.5281/zenodo.25078978](https://doi.org/10.5281/zenodo.25078978) |

## Cite

```bibtex
@misc{jung25026698,
  author = {Jung, Henry Chan},
  title = {Exact deletion losses and peak-pit replacements in small Condorcet domains},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25724553}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
