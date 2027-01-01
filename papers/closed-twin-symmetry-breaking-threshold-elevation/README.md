# Closed-Twin Symmetry Breaking and Threshold Elevation in Seven-Vertex Combinatorial Threshold-Linear Networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25775408](https://doi.org/10.5281/zenodo.25775408) · [All versions: 10.5281/zenodo.25301298](https://doi.org/10.5281/zenodo.25301298) · [Zenodo record](https://zenodo.org/records/25775408)

**Keywords:** combinatorial threshold-linear networks, closed-twin lift, symmetry breaking, Hurwitz stability, Sturm root isolation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior work on six-vertex combinatorial threshold-linear networks (CTLNs) under uniform external drive θ = θ₀1 identified three nonisomorphic noncliques M₁, M₂, M₃ admitting linearly asymptotically stable full-support equilibria, proved that M₁ and M₂ share an identical characteristic polynomial det (zI + A) and identical stability threshold q^(*)(M₁) = q^(*)(M₂) = 1 + u_(*) ∈ (29/25, 7/6), and left open how twin-vertex lifting to n = 7 alters stability and threshold bounds. We settle all open-twin lifts, record the closed-twin reduction (the weight-(2, 1, …, 1) case of Liu’s weighted clique blow-up reduction) with its explicit Cramer-numerator formula, and analyse three closed-twin lifts of M₁, M₂, M₃ in detail: M₁^(closed)(0), M₂^(closed)(0), and M₃^(closed)(1). First, we prove a universal open- versus closed-twin dichotomy (): every open-twin lift G^(open)(k) introduces an exact eigenvalue ε(1 + u) > 0 in the full-support Jacobian and is unconditionally unstable for all graphs, vertices k, and legal parameters (u, t), whereas every closed-twin lift G^(closed)(k) forces x_(k) = x_(n), factors (z + 1) out of det (zI + A), reduces the equilibrium Cramer numerators to column-k-doubled n × n determinants without requiring invertibility of the reduced matrix, and preserves all Cramer numerators identically whenever column k of the missing-arc matrix N is zero. Second, we prove an exact isospectral symmetry breaking between M₁ and M₂ at k = 0 (): M₁^(closed)(0) admits no linearly stable full-support equilibrium for any legal (u, t), whereas M₂^(closed)(0) preserves all six Cramer numerators, breaks the 7/6 barrier at (u, t) = (137/500, 10⁵) with q = 127,400/100,001 > 1.27, and has exact graph-specific threshold q^(*)(M₂^(closed)(0)) = 1 + u^(*) ∈ (1.274, 1.275), where u^(*) ≈ 0.274747 is the smallest positive root of L(u) = 227u⁶ + 774u⁵ + 1291u⁴ + 808u³ + 64u² − 576u + 128, certified via exact Sturm root isolation. Third, we establish a bounded-t stability island on M₃^(closed)(1) (): it is stable at the legal witnesses (1/20, 40), (1/100,101), and (1/100,200), and at u = 1/100 it is stable for legal t (t > 100) precisely when 100 < t < t_(max)(1/100), where t_(max)(1/100) ≈ 201.91784 ∈ (201.9135,201.9226) is certified by Sturm’s theorem. We further settle the remaining 15 closed-twin lifts of M₁, M₂, M₃ as unconditionally unstable across all legal (u, t) (Propositions and), completing the classification: among the 18 closed-twin lifts, only M₂^(closed)(0) and M₃^(closed)(1) admit linearly stable full-support equilibria. The polynomial identities, Sturm root isolations, positive witnesses, and negative controls of Theorems– and Propositions– are verified in exact rational arithmetic by a standalone pure-stdlib Python verifier. As a corollary of zero-column preservation, cloning vertex 0 of M₂^(closed)(0) a second time yields an eight-vertex network stable at (u, t) = (81/250, 10⁵) with q = 132,400/100,001 > 33/25 (with a triple root at z = −1, all eight Cramer numerators positive, and exact graph-specific threshold 1 + u_(b) ∈ (1.324, 1.325)), surpassing Liu’s n = 8 witness; further clones (n = 9, 10, 11) are stable at (32,471/100,000, 10⁵) with q = 132,471/100,001, all certified by a companion exact rational script.

Open question. Whether M₂^(closed)(0) is optimal among seven-vertex graphs, i.e. whether q^(*)(7) = 1 + u^(*). Iterated zero-column cloning does pass Liu’s n = 8 witness: M₂^(closed)(0) has zero columns 0 and 6, and cloning vertex 0 once more gives an eight-vertex graph with all eight Cramer numerators positive (the twin coordinates share 254,811/62,500), stable at (u, t) = (81/250, 10⁵) with q = 132,400/100,001 > 33/25 (exact rational check in evidence/verify_n8_double_clone.py; all c₁, …, c₈ > 0, Δ₁, …, Δ₇ …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_closed-twin-symmetry-breaking-threshold-elevation.pdf |  | `dac8cc8d38667f3cfb81d8a18b1a6de66b6a1646becca82d0ac647499155f480` | [Zenodo](https://zenodo.org/records/25775408/files/Jung_2026_closed-twin-symmetry-breaking-threshold-elevation.pdf?download=1) |
| closed-twin-symmetry-breaking-threshold-elevation-reproduction-1.0.5.zip |  | `713d81b437ea9b8759d1509703e648fa20e93b6fd4de05a0e9e3108518e1818f` | [Zenodo](https://zenodo.org/records/25775408/files/closed-twin-symmetry-breaking-threshold-elevation-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CTLN_CLOSED_TWIN_PASS pos_controls=3 neg_controls=3 q_26=126000/100001 q_274=127400/100001 sturm_m2=OK sturm_m3=OK ce_th`
- `verify_n8_double_clone.py` (-ISB, -ISBO): `n8_double_clone_ok=1 q=132400/100001 gt_33_25=1 c_pos=8/8 h_pos=7/7 b_pos=8/8 b3=47809/15625000 triple_root=1 n8_thresh_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25775408](https://doi.org/10.5281/zenodo.25775408) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25771859](https://doi.org/10.5281/zenodo.25771859) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25727714](https://doi.org/10.5281/zenodo.25727714) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25720506](https://doi.org/10.5281/zenodo.25720506) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654046](https://doi.org/10.5281/zenodo.25654046) |

## Cite

```bibtex
@misc{jung25301298,
  author = {Jung, Henry Chan},
  title = {Closed-Twin Symmetry Breaking and Threshold Elevation in Seven-Vertex Combinatorial Threshold-Linear Networks},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25775408}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
