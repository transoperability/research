# State-space symmetries and signed-coordinate orbit counts of Boolean networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-16 · Preprint · 26 pages

[Version DOI: 10.5281/zenodo.25243600](https://doi.org/10.5281/zenodo.25243600) · [All versions: 10.5281/zenodo.24705176](https://doi.org/10.5281/zenodo.24705176) · [Zenodo record](https://zenodo.org/records/25243600) · [한국어](README_KO.md)

**Keywords:** Boolean networks, asynchronous updating, hypercube automorphisms, product Bernoulli laws, prime valuation, Burnside orbit counting, terminal strongly connected components, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Addressing Mo and Bassler’s state-space symmetry problem for Boolean network families [1, § V], we combine a finite two- and three- node census with all-dimension structural theorems and exact signed- coordinate orbit counts. At N = 2, 10 of the 16 labeled wirings admit synchronous symmetries outside the hyperoctahedral group B2, whereas none does under single-node or general asynchronous updating; at N = 3 with common input, the synchronous and single-node groups have orders 1,152 and 16. On eight states, a self-contained prime-valuation proof shows that the single product Bernoulli law µp at p = (0.11, 0.23, 0.41) selects B3 at tolerance 10−11 in both exact rational and IEEE-754 bi- nary64 arithmetic without enumeration. In arbitrary dimension N ≥2, coordinatewise OR-recovery gives BN-equivariant bijections across all three update rules, proves that every fixed wiring S has asynchronous stabilizers Aasync1(S) = Agen async(S) = (Z2)N ⋊Aut(S), and yields BN for permutation-closed

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_vita-async-bn-symmetry.pdf](Jung_2026_vita-async-bn-symmetry.pdf) | 230,214 | `306254fb6705dcc0c2784ca3357bd98f40f63065a124b9b79495f46e48ef4728` | [Zenodo](https://zenodo.org/records/25243600/files/Jung_2026_vita-async-bn-symmetry.pdf?download=1) |
| vita-async-bn-symmetry-reproduction-1.0.2.zip | 291,994 | `aa9e90d0e099c883a8afa1c53ecf4113d20a04920ffbaf2b179ba83b3137be28` | [Zenodo](https://zenodo.org/records/25243600/files/vita-async-bn-symmetry-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AsyncBNSymmetryCensus.lean`: `'C2.repeatedInputSingleAsynchronous' does not depend on any axioms`
- `replay_signed_census_20261201.py` (-ISB, -ISBO): `VITA_SIGNED_CENSUS_PASS: CPython 3.12.13`
- `verify_all_n_and_k1.py` (-ISB, -ISBO): `k1_bfs_n1_n4: maps=10552 orbits=3,11,35,112_ok`
- `verify_async_bn_sym.py` (-ISB, -ISBO): `VITA_ASYNC_BN_SYMMETRY_PASS n2_all16=ok n3_rep=1152->16 n3_segre=48`
- `verify_burnside_and_tscc.py` (-ISB, -ISBO): `witness_[3,0,0,0]: sync={0,3} async1={0,1,2} gen={0,1,2,3}`
- `verify_single_law_proof.py` (-ISB, -ISBO): `survivors: exact_p=48 flt64_p=48 exact_p2=48 flt64_p2=48 joint=48`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25243600](https://doi.org/10.5281/zenodo.25243600) |

## Cite

```bibtex
@misc{jung24705176,
  author = {Jung, Henry Chan},
  title = {State-space symmetries and signed-coordinate orbit counts of Boolean networks},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25243600}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
