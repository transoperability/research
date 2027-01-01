# Universal One-Third Autocorrelation Ceiling and Weighted Word-Counting Generating Functions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25858923](https://doi.org/10.5281/zenodo.25858923) · [All versions: 10.5281/zenodo.25858922](https://doi.org/10.5281/zenodo.25858922) · [Zenodo record](https://zenodo.org/records/25858923)

**Keywords:** word-counting competitions, autocorrelation polynomial, generating function, biased coins, finite alphabets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Motivated by Grimmett and Grimmett’s analysis of finite-horizon word-counting competitions under fair binary coins (arXiv:2612.46520v1), we extend the Guibas–Odlyzko generating-function framework to arbitrary finite alphabets 𝒜 of size q ≥ 2 and arbitrary i.i.d. letter distributions μ. For any two distinct words w_(A), w_(B) ∈ 𝒜^(k) (k ≥ 2) with equal occurrence probability π = μ(w_(A)) = μ(w_(B)) > 0, we derive an exact weighted generating function for the win-probability gap Δ_(n) = W_(B)(n) − W_(A)(n) and prove that the fair-coin lexicographic sign-persistence rule breaks down for biased coins at minimal length k = 6 (witnessed by 001100 vs. 100001 at p = 3/4 and p = 4/5). Second, we prove a universal sharp autocorrelation ceiling: for every non-constant word w ∈ 𝒜^(k) and every probability distribution μ on 𝒜, the weighted self-overlap satisfies a_(μ)(w) < 1/3, approached arbitrarily closely by the alternating binary family (01)^(m) under fair coins. All finite identities, Markov dynamic-programming checks, and exhaustive small-length scans are reproduced exactly using pure-integer Python arithmetic.

Open question. Open: (1) Does Grimmett and Grimmett’s bound max (W_(A)(n), W_(B)(n)) < 1/2 (Theorem half) hold for all uniform q-ary distinct pairs (q ≥ 3) and all n ≥ 1? (2) What is the exact closed-form limit lim_(n → ∞)Δ_(n)/T_(n) as a function of (a, b, c, d) for pairs with a(1/2) ≠ b(1/2)? Start here: Run python3 -I -B verify_word_games.py and extend CHECK4 from (00, 01) to all q = 3, k = 3 pairs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_universal-one-third-autocorrelation-ceiling-weighted.pdf](Jung_2026_universal-one-third-autocorrelation-ceiling-weighted.pdf) | 119,152 | `836c08cf6a70bef1495f606c34509dbafca701703538812e5206c8dc66075387` | [Zenodo](https://zenodo.org/records/25858923/files/Jung_2026_universal-one-third-autocorrelation-ceiling-weighted.pdf?download=1) |
| universal-one-third-autocorrelation-ceiling-weighted-reproduction-1.0.0.zip | 129,383 | `b3b6570ee690adfa94009a755bd08c216ca5bb9319bc0fb1cea6b13abf7acce1` | [Zenodo](https://zenodo.org/records/25858923/files/universal-one-third-autocorrelation-ceiling-weighted-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_word_games.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_word_games.py` (-ISB, -ISBO): `WORD_GAMES_2612_46520_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25858923](https://doi.org/10.5281/zenodo.25858923) |

## Cite

```bibtex
@misc{jung25858922,
  author = {Jung, Henry Chan},
  title = {Universal One-Third Autocorrelation Ceiling and Weighted Word-Counting Generating Functions},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858923}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
