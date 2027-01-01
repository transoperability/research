# Floor-Protected Tullock Procurement Contests: Sybil-Proofness and Ex-Post Safety Below a Protocol-Known Cost Ceiling, and Lower Bounds Within the Proportional Class

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25766337](https://doi.org/10.5281/zenodo.25766337) · [All versions: 10.5281/zenodo.25584582](https://doi.org/10.5281/zenodo.25584582) · [Zenodo record](https://zenodo.org/records/25766337)

**Keywords:** decentralized procurement auctions, Sybil-proofness, ex-post safety, Tullock contest, Price of Anarchy, proportional allocation, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\\

## Abstract

In their study of decentralized procurement auctions, Garimidi, Neuder, and Roughgarden (arXiv:2603.27779v1; FC 2026, LNCS 16562, pp. 269–286) show that the Tullock procurement contest is Sybil-proof but not ex-post safe, whereas paid-as-bid allocation is ex-post safe but not Sybil-proof, and ask in Section 6 (pp. 18–19) for a mechanism achieving both properties with non-winner-take-all equilibria. We analyze this trade-off when the protocol knows an upper bound B₀ > 0 on supplier marginal costs (c_(i) ∈ [0, B₀]), and establish both negative and positive results within the class of additive Sybil-invariant proportional mechanisms (x_(i) = b_(i)/S, p_(i) = (b_(i)/S)P(S) for S > 0, with x_(i) = p_(i) = 0 at S = 0). On the negative side (restricted to the proportional class), no mechanism can be ex-post safe for unbounded costs c_(i) ∈ (0, ∞) while admitting a pure-strategy Nash equilibrium (PNE), and any proportional mechanism that is ex-post safe on [0, B₀] must satisfy P(S̃) − ∑_(i)c_(i)x̃_(i) ≥ ∑_(i)(B₀ − c_(i)) at every PNE; a discontinuous threshold-bonus mechanism attains this bound with equality and a unique PNE at S = S₀ when ∑_(i)(B₀ − c_(i))/(B_(max) − c_(i)) = 1, and admits a continuum of equilibria (with a strict bound whenever some c_(i) < B₀) when this sum is strictly less than 1. On the positive side, the continuous floor-protected Tullock family p_(i)(b) = (b_(i)/S)max (B_(max) − S^(k), B₀) (for real exponent k ≥ 1) is Sybil-proof and ex-post safe for all c_(i) ∈ [0, B₀]. Whenever at least one agent satisfies c_(i) < B₀, it admits a unique, full-participation, non-winner-take-all PNE for every c ∈ [0, B₀]^(n) if B_(max) ≥ n(1 + (n − 1)/k)B₀ (uniqueness fails when every c_(i) = B₀, where floor-region profiles in which every opponent bid sum already reaches the floor region are also equilibria), and this threshold is sharp as a universal bound: at c = 0 no such PNE exists below it, although for a fixed c ≠ 0 equilibrium can exist below the threshold, with on-equilibrium payment at the threshold reaching nB₀ at c = 0 and social cost at most B₀, so that PoA ≤ B₀/c_(min) when c_(min) > 0 (asymptotically tight as n → ∞ for every k); the underlying k-Tullock share rule has the valuation-efficiency constant (k) = (2√(k)+1)/(√(k)+1)^2 over all valuation vectors (the classical 3/4 at k = 1). Independent integer verifiers in Python and ISO C99 check finite parameter instances and algebraic identities, and a companion Lean 4 file checks cleared-denominator integer algebra and rational witnesses only (without formalizing the game, PNE, limits, or general existence/uniqueness).

Open question. All negative results (Theorems (in the paper)– (in the paper)) hold strictly within the additive proportional class. Three questions remain open: (1) whether Theorem (in the paper) extends to arbitrary non-proportional, anonymous, continuous, Sybil-proof single-bid procurement mechanisms under unbounded costs (without Sybil-proofness it does not: paid-as-bid α-PAR with α > n/(n − 1) is ex-post safe and has a PNE [cited in the paper]); (2) for fixed finite n, whether some continuous, unique-PNE …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_floor-protected-tullock.pdf |  | `c694ba8ac5271b6154d7b62b96840dd7fe40bf6d7cda9d23a5b6a0fdc02cf727` | [Zenodo](https://zenodo.org/records/25766337/files/Jung_2026_floor-protected-tullock.pdf?download=1) |
| floor-protected-tullock-reproduction-1.0.7.zip |  | `aed38683ee0d74aabed7dcd6eb4070c5ce98c0879e3d846a9aa319e6baa36aa5` | [Zenodo](https://zenodo.org/records/25766337/files/floor-protected-tullock-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `roughgarden_2603_27779_sybil_expost_safe_proof.lean`: `'RoughgardenProcurement2603.thm12_concrete_rational_witnesses_certified' does not depend on any axioms`
- `verify_roughgarden_2603_27779_sybil_expost_safe.c` (-O0, -O3): `PASS ROUGHGARDEN_2603_27779_SYBIL_EXPOST_SAFE SYBIL=540 SAFETY=540 SOS=180 GAMMA1_PNE=40 HIGHER_GAMMA=25 JT_POA=102 SUIT`
- `check_independent_sybil_procurement.py` (-ISB, -ISBO): `RESULT PASS mutation=0`
- `verify_roughgarden_2603_27779_sybil_expost_safe.py` (-ISB, -ISBO): `PASS ROUGHGARDEN_2603_27779_SYBIL_EXPOST_SAFE SYBIL=540 SAFETY=540 SOS=180 GAMMA1_PNE=40 HIGHER_GAMMA=25 JT_POA=102 SUIT`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25766337](https://doi.org/10.5281/zenodo.25766337) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25754194](https://doi.org/10.5281/zenodo.25754194) |
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25631753](https://doi.org/10.5281/zenodo.25631753) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25617142](https://doi.org/10.5281/zenodo.25617142) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25606219](https://doi.org/10.5281/zenodo.25606219) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25584753](https://doi.org/10.5281/zenodo.25584753) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25584583](https://doi.org/10.5281/zenodo.25584583) |

## Cite

```bibtex
@misc{jung25584582,
  author = {Jung, Henry Chan},
  title = {Floor-Protected Tullock Procurement Contests: Sybil-Proofness and Ex-Post Safety Below a Protocol-Known Cost Ceiling, and Lower Bounds Within the Proportional Class},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25766337}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
