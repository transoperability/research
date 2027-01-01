# Literal Sharpness and Reservation Barriers for Greedy Combinatorial Auctions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25848830](https://doi.org/10.5281/zenodo.25848830) · [All versions: 10.5281/zenodo.25820233](https://doi.org/10.5281/zenodo.25820233) · [Zenodo record](https://zenodo.org/records/25848830)

**Keywords:** combinatorial auctions, risk-averse truthfulness, greedy mechanism, reservation menus, mechanism design, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Latif Eliaz and Rica Gonen (One Agent Short of Truthful: Near-Optimal Multi-Minded Combinatorial Auctions Beyond VCG, arXiv:2612.35962v1, 2026) prove that the greedy XOR auction G^(xor) has RAT-degree exactly n − 2 for every l ≥ 0 and n ≥ 3 (Theorem 4.4; the upper bound ≤ n − 2 is Theorem 4.1), and that for l > 0 no individually rational ‘(M1)’ payment rule q_(x)(r_(−i)) ≥ 0 keeping the G^(xor) allocation lifts its RAT-degree above n − 2 (Proposition 5.1). We answer the two literal Proposition 5.1 questions in Section 9 Open Problem (2) and the reservation question of Remark H.4 in the negative, while keeping the weak-IIA part of Open Problem (2) and Section 5.1’s grounded-menu question open. First, at l = 0 and every n, m ≥ 2, a discontinuous, non-grounded ‘(M1)’ payment rule q^(switch) (encoding a target bundle in ⌊1/w_(min)⌋ mod (2^(m) − 1) on the minimum inactive bid) lifts G^(xor) to exact RAT-degree n − 1. Second, for every l ≥ 0 and n, m ≥ 2, a signed ‘(M1)’ payment rule q^(neg) allowing negative winner prices (positive transfers, unbounded subsidy 1/w_(min)) lifts G^(xor) to exact RAT-degree n − 1 while retaining G^(xor)’s √(2m) approximation ratio at l = 1/2. Third, for every l > 0, n ≥ 3, and m ≥ 4, the reservation variant G^(res) remains capped at RAT-degree at most n − 2 using only goods inside M (strictly > m/2 bundles for all m ≥ 5, and extending to relaxed caps |x| ≤ c|s_(f)| whenever m > c + 2).

Open question. (1) Whether grounded or (M2)-compliant menu mechanisms reach degree n − 1 at l = 0 with the G^(xor) allocation (Section 5.1); (2) whether active-only (𝒢(r_(−i))-measurable) payment rules reach degree n − 1 at l = 0; (3) whether breaking weak IIA is necessary for RAT-degree n − 1 (the remaining part of Open Problem (2)); and (4) the boundary regime m ≤ c + 2 for relaxed reservation caps. Start here. Run python3 -I -B verify_eliaz_gonen_2612_35962_rat_menus_reservations.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_literal-sharpness-reservation-barriers-greedy-combinatorial.pdf](Jung_2026_literal-sharpness-reservation-barriers-greedy-combinatorial.pdf) | 134,753 | `6ce6658b12fb1b16c2a5b5390261552a10be9c2b7caf97e1205a709444b43b72` | [Zenodo](https://zenodo.org/records/25848830/files/Jung_2026_literal-sharpness-reservation-barriers-greedy-combinatorial.pdf?download=1) |
| literal-sharpness-reservation-barriers-greedy-combinatorial-reproduction-1.0.2.zip | 154,846 | `49f88f5f99ddec0998619880992a7868b5259dd9af6f2ab88da12550ead2c4cf` | [Zenodo](https://zenodo.org/records/25848830/files/literal-sharpness-reservation-barriers-greedy-combinatorial-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verify_eliaz_gonen_2612_35962_rat_menus_reservations.c`, `verify_eliaz_gonen_2612_35962_rat_menus_reservations.lean`, `verify_eliaz_gonen_2612_35962_rat_menus_reservations.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_eliaz_gonen_2612_35962_rat_menus_reservations.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_eliaz_gonen_2612_35962_rat_menus_reservations.lean`: ` Quot.sound]`
- `verify_eliaz_gonen_2612_35962_rat_menus_reservations.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25848830](https://doi.org/10.5281/zenodo.25848830) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25825194](https://doi.org/10.5281/zenodo.25825194) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820234](https://doi.org/10.5281/zenodo.25820234) |

## Cite

```bibtex
@misc{jung25820233,
  author = {Jung, Henry Chan},
  title = {Literal Sharpness and Reservation Barriers for Greedy Combinatorial Auctions},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25848830}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
