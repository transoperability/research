# Remembering only the last question: size-one memory Mastermind and the price of forgetting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-09 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.24987086](https://doi.org/10.5281/zenodo.24987086) · [All versions: 10.5281/zenodo.24558403](https://doi.org/10.5281/zenodo.24558403) · [Zenodo record](https://zenodo.org/records/24987086)

**Keywords:** Mastermind, memory-restricted search, size-one memory, black-peg Mastermind, search games, Lean 4, DRAT, price of forgetting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Jäger and Peczarski (Theoret. Comput. Sci. 596, 2015; IWOCA 2014 problems) asked whether a Mastermind codebreaker that keeps only its last question and the answer to it ever needs more questions in the worst case than one with unbounded memory. They settled two pegs in black-white Mastermind and up to three pegs in black-peg Mastermind, and left eight small cases open.
This paper settles the eight cases: size-one memory attains the unbounded-memory optimum. The same holds for every entry of their black-white table of optimal worst-case values (54 entries, 38 of them already covered by their results or trivial) and for the black-peg pairs marked '=' in the paper. For black-peg Mastermind with four pegs it proves b1(4,c) = c+3 for every c ≥ 5, which equals their value b(4,c). It also determines b(5,5) = 8 and b(6,5) = 9 (previously known to lie between 8 and 9 and between 8 and 10) and b(p,2) for 9 ≤ p ≤ 14. On the classic board size-one memory attains both average optima of Koyama and Lai (5625/1296 and 5626/1296). On a weighted three-peg, four-colour board the full-history optimum is 646/216, every last-pair strategy needs 647/216, and one remembered bit restores 646/216. The worst-case question itself remains open.
Files: the paper (PDF); an archive with the strategy tables, the checking programs, the Lean files, the all-colours proof and the certificates (start with shasum -a 256 -c SHA256SUMS and python3 -B verify.py quick, see README.md); and a companion archive with the CNF/DRAT pair for the fixed 4×4 opening.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.
Use of AI tools: AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.
Version 1.0.2 clarifies the verification and replay documentation.
Open question. Conjecture 1: $f_1(p,c)=f(p,c)$ and $b_1(p,c)=b(p,c)$ for all $p,c$ — forgetting never costs a question in the worst case. The next unresolved case in the two-colour sequence is black-peg with $p=15$: $9\le b(15,2)\le b_1(15,2)\le 10$, the upper bound given by the size-one table binary/size_one_15_2_k10.json replayed on all 32,768 secrets; for one specific size-one table every repair keeping its first six questions leaves at least 460 secrets needing a tenth question, so a 9-question strategy must differ early. Theorem 3 settles four pegs; five pegs and every $c$ is the natural next case. First challenge: black-peg $p=15, c=2$: a 9-question size-one table, or a refutation of 9 Start from: binary/size_one_15_2_k10.json, check.py, first_question/unbounded_minimax.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_size-one-memory-mastermind.pdf](Jung_2026_size-one-memory-mastermind.pdf) | 131,034 | `md5:581349f324f73d3c9c35f91fa386b38f` | [Zenodo](https://zenodo.org/records/24987086/files/Jung_2026_size-one-memory-mastermind.pdf?download=1) |
| size-one-memory-mastermind-1.0.1-drat-companion.zip | 28,298,357 | `md5:febbf2eac1aca340321e5c7a327c132c` | [Zenodo](https://zenodo.org/records/24987086/files/size-one-memory-mastermind-1.0.1-drat-companion.zip?download=1) |
| size-one-memory-mastermind-1.0.3.zip | 15,897,623 | `md5:40c360ffbeaa7c8fffd525020c32a10e` | [Zenodo](https://zenodo.org/records/24987086/files/size-one-memory-mastermind-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `CLAIM_STATUS.md`, `LICENSE`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TRUST_BASE.md`, `VERIFY_MAP.md`, `all_colours`, `binary` …). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-09 | [10.5281/zenodo.24987086](https://doi.org/10.5281/zenodo.24987086) |
| 1.0.2 | 2026-11-29 | [10.5281/zenodo.24641590](https://doi.org/10.5281/zenodo.24641590) |
| 1.0.1 | 2026-11-27 | [10.5281/zenodo.24584298](https://doi.org/10.5281/zenodo.24584298) |
| 1.0.0 | 2026-11-26 | [10.5281/zenodo.24558404](https://doi.org/10.5281/zenodo.24558404) |

## Cite

```bibtex
@misc{jung24558403,
  author = {Jung, Henry Chan},
  title = {Remembering only the last question: size-one memory Mastermind and the price of forgetting},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24987086}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
