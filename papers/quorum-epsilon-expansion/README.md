# Quorum Rules and the Spread of Misalignment in Agent Teams under ε-Expansion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25776003](https://doi.org/10.5281/zenodo.25776003) · [All versions: 10.5281/zenodo.25547769](https://doi.org/10.5281/zenodo.25547769) · [Zenodo record](https://zenodo.org/records/25776003)

**Keywords:** AI agent teams, misalignment, quorum rules, epsilon-expansion, Bernstein polynomials, drift sign threshold, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Balcan and Blum (arXiv:2612.31309v1) prove that in cooperative teams of learning agents whose joint action distribution satisfies ε-expansion (Definition 3.1), a single misaligned agent can trigger a spiral in which almost all actions become accepted as misaligned (Lemmas 3.5–3.6 and Theorem 3.7), and ask in Section 5 (Open Question 1) which alternative learning dynamics—such as requiring multiple agents to perform an action before accepting it—are less prone to spreading misalignment. This paper studies one such dynamic, the k-of-n quorum rule, directly within their Definition 3.1 framework, and in a concrete correlated uniform-noise instantiation of the noisy-observation setting of their Theorem 3.3 (the instantiation is ours; see Section 4). We establish four exact results (Theorems 1–4). First, in the one-dimensional threshold setting, explicit symmetric ε-expanding distributions 𝒟_((r))⁻ (1 ≤ r ≤ n − 1) satisfy Definition 3.1 for all asymmetric threshold profiles, while on symmetric threshold states the 2-of-n quorum adds nothing (Q₂ = All) at r = 1 and the (n − 1)-of-n quorum coincides with the union event (Q_(n − 1) = U) at r = n − 1; thus ε-expansion alone does not determine quorum containment. Second, under (k, ε)-quorum expansion, Pr (k ≤ W ≤ n − 1) ≥ εmin (Pr (All), Pr (W ≤ k − 1)), and a separate joint quorum assumption replacing the pairwise Assumption 3.4, the algebraic conclusions of Lemmas 3.5–3.6 carry over verbatim to Pr (All^(t + 1)). Third, in our correlated uniform-noise model a_(i) = clip_([0, 1])(z + ξ_(i)) with z ∼ Unif[0, 1] and ξ_(i) ∼ Unif[−δ, δ] (0 < δ ≤ 1/2), the interior disagreement weight spectrum is exactly uniform, p_(r)(η) = 2δ/(n + 1) (1 ≤ r ≤ n − 1), giving exact interior one-step expected mass drift Δ_(k)(η) = δ(n + 1 − 2k)/(n + 1) and majority drift-sign threshold k^(*)(n) = ⌈(n + 1)/2⌉; at (n, k) = (4, 2) with η = δ = 1/10, correlated noise has positive drift (+1/50) whereas independent views have negative drift (−477/10000). Fourth, for small misalignment η ∈ (0, δ] with t = (η + δ)/(2δ), the one-step drift satisfies the closed-form Bernstein–expectation identity Δ_k()/(2δ) = (1)/(n+1)E[(Bin(n+1,t)-k)_+] - t^2/2, implying no near-zero sign change for n ≤ 5, a minimal one-step drift sign-change witness at (n, k) = (6, 3) (F_(6, 3)(1/2) = −5/448 < 0 < 135027/939524096 = F_(6, 3)(9/16)), a strict sub-half sign-change witness at (n, k) = (9, 4), and asymptotic near-zero threshold k₀^(*)(n)/n → 3/8. These results contribute to Open Question 1 without resolving it; iterated quorum dynamics, Balcan and Blum’s Open Question 2 (negative examples), halfspaces, adversarial agents, and worst-case support closure remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_quorum-epsilon-expansion.pdf |  | `00791a2ac9868129f7494074883a2bd2a2beba7322cba4e2f834b67585249613` | [Zenodo](https://zenodo.org/records/25776003/files/Jung_2026_quorum-epsilon-expansion.pdf?download=1) |
| quorum-epsilon-expansion-reproduction-1.0.2.zip |  | `fdcf38603aa905bcb8b4651be67c140a2900b4d8ea50e8c8797dc269df7cb853` | [Zenodo](https://zenodo.org/records/25776003/files/quorum-epsilon-expansion-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_quorum.c` (-O0, -O3): `THEOREM4_K0_TABLE_N2_TO_N12: 2,2,3,3,3,4,4,4,5,5,6`
- `verify.py` (-ISB, -ISBO): `THEOREM4_THRESHOLDS_N2_TO_N12: [(2, 2, 2), (3, 2, 2), (4, 3, 3), (5, 3, 3), (6, 3, 4), (7, 4, 4), (8, 4, 5), (9, 4, 5), `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25776003](https://doi.org/10.5281/zenodo.25776003) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25617314](https://doi.org/10.5281/zenodo.25617314) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25547770](https://doi.org/10.5281/zenodo.25547770) |

## Cite

```bibtex
@misc{jung25547769,
  author = {Jung, Henry Chan},
  title = {Quorum Rules and the Spread of Misalignment in Agent Teams under ε-Expansion},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25776003}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
