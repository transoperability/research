# Pivot-Optimal Apéry Envelopes and Progressive-Step Surplus Peeling for Arbitrary Coprime k-Tuples

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25858581](https://doi.org/10.5281/zenodo.25858581) · [All versions: 10.5281/zenodo.25624726](https://doi.org/10.5281/zenodo.25624726) · [Zenodo record](https://zenodo.org/records/25858581)

**Keywords:** Frobenius problem, Apery set, pivot optimality, progressive surplus peeling, bounded multiplicities, jump-peel, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier Apéry-set bounded-multiplicity Frobenius window theorems fixed the pivot modulus at the smallest generator and imposed a uniform surplus step threshold n_(p)a_(p) ≥ G + a_(max)^(sur) − 1. We improve both points for arbitrary coprime k-tuples (a₀, …, a_(k − 1)) (k ≥ 2, a_(j) ≥ 2, gcd (a₀, …, a_(k − 1)) = 1). Because the minimal-value Apéry elements w^((p))(r) are unique while their representations w^((p))(r) = ∑_(j ≠ p)c_(r, j)^((p))a_(j) need not be, we standardize the Apéry envelope as the minimum M_(env)^((p)) = min ∑_(j ≠ p)(max_(r)c_(r, j)^((p)))a_(j) over all choices of minimal-value representations. First, sorting non-pivot generators in nondecreasing order a_(π(1)) ≤ … ≤ a_(π(k − 1)) and peeling surpluses sequentially yields a progressive sufficient condition B_(r − 1) ≥ G + a_(π(r)) − 1 (for each r with s_(π(r)) > 0) and a single overlap condition C₀ ≥ 2M_(env)^((p)) − 1 (which already implies C₀ ≥ 2G since M_(env)^((p)) ≥ G + a_(p) − 1). An adjacent-exchange proof shows ascending order is optimal among all peeling orders. On the McNugget triple (6, 9, 20) with surplus (2, 2), this drops the pivot multiplicity required by the sufficient condition from n₀ = 11 to n₀ = 9 (saving 18.2% of required pivot capacity; the condition is not necessary, as the window is already full at n₀ = 6 and first fails at n₀ = 5). Second, we show that M_(env)^((p)) is not in general minimized at the smallest generator nor monotone in a_(p): under the minimum-envelope definition, the middle pivot cuts M_(env)^((p)) by 42.2% on (11, 12, 21) (85 vs. 147), 42.0% on (11, 15, 18) (94 vs. 162), and 37.9% on (9, 16, 20) (87 vs. 140), while the largest pivot wins on (11, 16, 17) (102 vs. 107 vs. 165, saving 38.2%). A pure-integer dual-mode verifier checks exact minimum envelopes (including a k = 4 optimal-pivot tie (8, 10, 15, 37) with M_(env) = (82, 84, 89, 82)), 9 progressive window configurations (340 exhaustive interior integers plus 12 spot points), 4 witness constructions, 4 sharpness checks, McNugget’s actual threshold (n₀ = 6 full, n₀ = 5 fails), and the unbounded-gap family (2, 2t, 4t + 1) for t = 2, …, 9 with zero failures; a --scan40 mode reproduces the 7,669-triple pivot-search-window census.

Open question. Complexity of M_(env)^((p)) minimization. Computing M_(env)^((p)) = min ∑_(j ≠ p)(max_(r)c_(r, j)^((p)))a_(j) jointly over all minimal-value Apéry representations is a minimax integer program. For k = 3, any representation (x, y) of w = w^((p))(r) with xb + yc = w satisfies x + y ≤ a_(p) − 1: stacking the summands one at a time yields x + y + 1 partial sums 0 = s₀ < s₁ < … < s_(x + y) = w, so if x + y ≥ a_(p) two partial sums coincide modulo a_(p) and removing their difference gives a strictly …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| pivot-optimal-ap-ry-envelopes-progressive-reproduction-1.0.10.zip | 206,261 | `15bc50417961e5ad1e6f3d77d503f95826be6f673cbb21875dbcb360f0ed550e` | [Zenodo](https://zenodo.org/records/25858581/files/pivot-optimal-ap-ry-envelopes-progressive-reproduction-1.0.10.zip?download=1) |
| [Jung_2026_pivot-optimal-ap-ry-envelopes-progressive.pdf](Jung_2026_pivot-optimal-ap-ry-envelopes-progressive.pdf) | 184,501 | `421ec3dead6d1f366349f0fb10aa5282807256a9f4e65136f9117e2aa7002649` | [Zenodo](https://zenodo.org/records/25858581/files/Jung_2026_pivot-optimal-ap-ry-envelopes-progressive.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq33.py` (-ISB, -ISBO): `SUMMARY PASSED=25 FAILED=0 PROG_CASES=9 WIN_INTS=352 PIVOT_CHECKS=6 SHARP_CHECKS=6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2027-01-01 | [10.5281/zenodo.25858581](https://doi.org/10.5281/zenodo.25858581) |
| 1.0.9 | 2027-01-01 | [10.5281/zenodo.25855693](https://doi.org/10.5281/zenodo.25855693) |
| 1.0.8 | 2027-01-01 | [10.5281/zenodo.25853534](https://doi.org/10.5281/zenodo.25853534) |
| 1.0.7 | 2027-01-01 | [10.5281/zenodo.25849586](https://doi.org/10.5281/zenodo.25849586) |
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25832488](https://doi.org/10.5281/zenodo.25832488) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25726904](https://doi.org/10.5281/zenodo.25726904) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25714622](https://doi.org/10.5281/zenodo.25714622) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25705612](https://doi.org/10.5281/zenodo.25705612) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25702017](https://doi.org/10.5281/zenodo.25702017) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25700485](https://doi.org/10.5281/zenodo.25700485) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624727](https://doi.org/10.5281/zenodo.25624727) |

## Cite

```bibtex
@misc{jung25624726,
  author = {Jung, Henry Chan},
  title = {Pivot-Optimal Apéry Envelopes and Progressive-Step Surplus Peeling for Arbitrary Coprime k-Tuples},
  year = {2027},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858581}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
