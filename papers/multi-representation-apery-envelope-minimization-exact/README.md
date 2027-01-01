# Multi-Representation Apery Envelope Minimization via Exact Branch-and-Bound for Arbitrary Coprime k-Tuples

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25416021](https://doi.org/10.5281/zenodo.25416021) · [All versions: 10.5281/zenodo.25416020](https://doi.org/10.5281/zenodo.25416020) · [Zenodo record](https://zenodo.org/records/25416021)

**Keywords:** Frobenius problem, Apery set, minimax optimization, tied representations, bounded multiplicities, jump-peel, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Previous bounded-multiplicity Frobenius window theorems fixed an arbitrary single minimal-value representation for each element w^((p))(r) of the Apéry set Ap(S; a_(p)), leaving open whether joint optimization across tied representations can strictly shrink the Apéry envelope M_(env)^((p)) = ∑_(j ≠ p)(max_(r)c_(r, j)^((p)))a_(j). We formulate this problem as an exact minimax integer program over the tied minimal-representation sets ℛ_(p)(r) = {c ∈ ℤ_(≥ 0)^(k): c_(p) = 0, ∑_(j ≠ p)c_(j)a_(j) = w^((p))(r)}, prove a forced coordinatewise lower bound M_(lb)^((p)) ≤ M_(env)^((p, *)) that certifies global optimality whenever M_(env)^((p, *)) = M_(lb)^((p)), and solve the program exactly via deterministic pure-integer branch-and-bound. Every feasible selection preserves the conductor G, pivot a_(p), and the O(k) progressive-step witness algorithm of earlier work. On minimal (irreducible) k = 4 coprime generating sets, joint tie-breaking cuts M_(env)^((p)) dramatically: from 75 down to 45 on (8, 12, 15, 18) (40.0% reduction; capacity threshold 2M_(env) − 1 drops from 149 to 89), from 65 to 39 on (8, 12, 13, 14) (40.0%), from 96 to 60 on (9, 12, 16, 20) (37.5%), and from 76 to 50 on (10, 11, 13, 15) (34.2%). Remarkable tightness emerges: all six tested minimal k = 4 families attain M_(env)^((p, *)) = M_(lb)^((p)) with zero optimality gap. A pure-integer dual-mode verifier checks 12 assertions covering 305 interior integers with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multi-representation-apery-envelope-minimization-exact-reproduction-1.0.0.zip | 159,246 | `f27e25eea5087592403177767870c6512f4796450e68ecfc477437048d6ea0be` | [Zenodo](https://zenodo.org/records/25416021/files/multi-representation-apery-envelope-minimization-exact-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_multi-representation-apery-envelope-minimization-exact.pdf](Jung_2026_multi-representation-apery-envelope-minimization-exact.pdf) | 152,073 | `724d79909346da71f9673482881ea54912371234bc973ea15f5bbb408dd2ffc8` | [Zenodo](https://zenodo.org/records/25416021/files/Jung_2026_multi-representation-apery-envelope-minimization-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq34.py` (-ISB, -ISBO): `SUMMARY PASSED=12 FAILED=0 OPT_CASES=6 LB_TIGHT=6 WIN_INTS=305 JP_CHECKS=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25416021](https://doi.org/10.5281/zenodo.25416021) |

## Cite

```bibtex
@misc{jung25416020,
  author = {Jung, Henry Chan},
  title = {Multi-Representation Apery Envelope Minimization via Exact Branch-and-Bound for Arbitrary Coprime k-Tuples},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25416021}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
