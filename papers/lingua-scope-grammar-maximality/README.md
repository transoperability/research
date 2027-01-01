# Component-root bounds and negation collisions in scope grammars

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-19 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25395543](https://doi.org/10.5281/zenodo.25395543) · [All versions: 10.5281/zenodo.24730659](https://doi.org/10.5281/zenodo.24730659) · [Zenodo record](https://zenodo.org/records/25395543) · [한국어](README_KO.md)

**Keywords:** scope grammar, read-once Boolean functions, operator words, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the positive scope grammar of Turaev and John, the maximality problem reduces to bounds on the two normal-form root counts at shorter lengths. A convolution identity for the alternating counts holds in every degree. The Lean 4 kernel checks the component-product identity, the conditional inequality, and a Boolean equality for a three-atom example with two negations. The positive root, total, and increment bounds are verified through 23 atoms. For exactly one prefix negation, the monotonicity signature of essential variables separates distinct scopes and normal forms, so a product of positive reading counts gives the number of Boolean classes for each scope in O(n⁴) arithmetic operations. By contrast, when two prefix negations interact, double-negation polarity cancellation merges distinct scopes into one Boolean function, already on three atoms. For any skeleton with two prefix negations, the monotonicity signature isolates all scope collisions inside the co-terminating nested family, and a canonical minimal-endpoint characterization removes all double-negation associative overcounts on that family, yielding an exact all-order O(n⁵) counting formula for two prefix negations. The positive root bound at arbitrary length and exact counting for three or more negations remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_lingua-scope-grammar-maximality.pdf](Jung_2026_lingua-scope-grammar-maximality.pdf) | 156,257 | `4fa8392a8792b34dac6965d951968a8b557814017b833362b4250f7d70120b0f` | [Zenodo](https://zenodo.org/records/25395543/files/Jung_2026_lingua-scope-grammar-maximality.pdf?download=1) |
| lingua-scope-grammar-maximality-reproduction-1.0.4.zip | 188,614 | `8483285ec996eb6785b1ffae2b5d97e4acbd62e6500d6b683cb9a253f2256e92` | [Zenodo](https://zenodo.org/records/25395543/files/lingua-scope-grammar-maximality-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_conj712.c` (-O0, -O3): `n=21: best_R=   255680170 (alt=   255680170, ok=1, 2nd=   202498440) | best_inc=   512784142 (alt_inc=   512784142, ok=1`
- `check_suffix_flip.c` (-O0, -O3): `m=16 (n=17): fails_any(<)=0, fails_strict(<=)=0, fails_first_or_last(<)=108`
- `check_t0_bound.c` (-O0, -O3): `n=22: max_T01=   512072241 vs U(n)=   512072241 | equal=1`
- `ScopeGrammarBounds.lean`: `'ScopeGrammar.demorgan_scope_collision' does not depend on any axioms`
- `build_scope_certs.py` (-ISB, -ISBO): `C REPLAY PASS: maxima and increments n=2..23, roots n=2..23, suffix n=3..17`
- `verify_scope_grammar.py` (-ISB, -ISBO): `LINGUA SCOPE GRAMMAR VERIFIED (-O IMMUNE): oracle_n2_7=OK gf_u_conv_a=2..200 exhaustive_n2_11=OK certs_n23=A(23)=2471150`
- `verify_two_neg_exact_104rc1.py` (-ISB, -ISBO): `TWO-NEGATION EXACT FORMULA VERIFIED (-O IMMUNE): skeletons_n2_6=702/702 fixed_j_slices=1538/1538 skeletons_n7_rep=672/67`
- `verify_two_neg_regimes.py` (-ISB, -ISBO): `TWO-NEGATION REGIME DECOMPOSITION VERIFIED (-O IMMUNE): skeletons_n2_6=702/702 cross_collisions=0 disj_exact=702/702 str`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-19 | [10.5281/zenodo.25395543](https://doi.org/10.5281/zenodo.25395543) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25272117](https://doi.org/10.5281/zenodo.25272117) |

## Cite

```bibtex
@misc{jung24730659,
  author = {Jung, Henry Chan},
  title = {Component-root bounds and negation collisions in scope grammars},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25395543}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
