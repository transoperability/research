# Changelog

## 1.0.3 (2026-12-26)

Post-release review revision of version 1.0.2 (`doi:10.5281/zenodo.25633348`).

### Fixed
- **Author block URL duplication:** Replaced the duplicated `www.transoperability.com` line on page 1 with `www.transoperability.com · www.transoperability.org`.
- **Abstract rank-1 phrasing:** Explicitly stated that rank 1 is exhausted directly (`100` pairs at `k=3` with no pure-Z cubic, `25` pairs at `k=4` with unique reducible `(x-1)(x-5)^3`), leaving the `354,928` rank-2/3 canonical pairs.
- **Metadata hygiene:** Cleaned `pdfkeywords` to topical terms only, updated page-1 DOI block to Concept DOI `10.5281/zenodo.25317789` and previous versions (`1.0.2`, `1.0.1`, `1.0.0`), omitted unminted version `1.0.3` DOI from page 1 and `CITATION.cff`, and removed `\nolinkurl`.
- Unchanged from 1.0.2: `evidence/verify.py` (byte-identical).

## 1.0.2 (2026-12-25)

Post-release review revision of version 1.0.1 (`doi:10.5281/zenodo.25617837`) and version 1.0.0 (`doi:10.5281/zenodo.25317790`; concept record `doi:10.5281/zenodo.25317789`).

### Fixed
- **Rank-1 quinary exhaustion ($n=1$):** Added the missing rank-1 case ($100$ pairs at $k=3$, $25$ pairs at $k=4$) to Theorem 1 and `evidence/verify.py`, showing $0$ pure-$\mathbb{Z}$ polynomials at $k=3$ and exactly $1$ pure-$\mathbb{Z}$ polynomial $(x-1)(x-5)^3$ at $k=4$ (reducible, no irreducible polynomial). Total exact evaluations updated to $380{,}128$.
- **Galois-group and Dedekind proofs:** Tightened the justification for the Galois groups of $q_3$, $q_{4,1}$, $q_{4,2}$, $q_{4,3}$, and $s_7$ using Dedekind's theorem on factoring modulo good primes (citing Conrad's note) and explicit discriminant checks.
- **Metadata, citations, and verifier hygiene:** Updated `CITATION.cff` (`type: article`, `date-released: "2026-12-25"`, concept and previous DOIs), added the sister paper citation (`10.5281/zenodo.25421686`), added `--negative` (exit 1) and invalid-flag (exit 2) CLI handling to `evidence/verify.py`, and ensured clean standard-library-only execution under `-I -S -B -W error`.

## 1.0.1 (2026-12-23)

Post-release review revision of version 1.0.0 (`doi:10.5281/zenodo.25317790`).

### Fixed
- **Abstract and Introduction scope:** Narrowed opening claims from "resolve both open questions" to answering parts of (Q1) (sizes $k=3,4$ across all $n \ge 1$) and (Q2) (minimum dimension $n=5$ for $S_7$ and any $\mathbb{Q}$-irreducible septic). Explicitly left (Q1) for $k \ge 5$ and the full degree-$7$ classification for $n \ge 5$ open.
- **Theorem 2 minimum-dimension proof ($\mathbb{F}_2^4$ barrier):** Added the complete $\mathrm{GL}_4(\mathbb{F}_2)$ orbit-reduction proof showing that all $5$ row orbits ($105, 280, 420, 1{,}680, 2{,}520$) times all $5{,}005$ pointed column sets ($25{,}025$ pairs) yield $33$ distinct characteristic polynomials: $32$ with an integer root in $\{0,\dots,49\}$ and the reducible product $(x^2-12x+16)(x^5-37x^4+492x^3-2832x^2+6656x-4096)$. Added the translation sign-invariance argument extending the $n \le 4$ barrier to arbitrary non-pointed $7\times 7$ pairs. Removed the resolved $\mathbb{F}_2^4$ open question.
- **Largest-root bracket proofs (Theorems 1 and 2):** Replaced bare sign-flip assertions with exact sign-flip plus Taylor-shift positivity certificates showing all coefficients of $p(x+U)$ are strictly positive for $p \in \{q_{4,1}, q_{4,2}, q_{4,3}, s_7\}$, ruling out any real root $\ge U$.
- **Transitive/reducible distinction and header hygiene:** Clarified that Theorem 1's exclusion of $A_3, A_4, D_4, V_4, C_4$ applies to $\mathbb{Q}$-irreducible (transitive) spectra (noting the reducible quartic $(x^2-11x+25)(x^2-5x+5)$ has intransitive group $V_4$). Fixed the Concept record DOI in the header to `doi:10.5281/zenodo.25317789`. Removed unseeded random-trial claims from the verified scope.
- **Verifier (`evidence/verify.py`):** Added exact $\mathbb{F}_2^4$ orbit exhaustion (`25,025` pairs) and integer Taylor-shift positivity checks (`taylor_pos=3/3` for $q_{4,i}$ and `taylor_pos=1/1` for $s_7$). Replaced `%` operators with `divmod`-based `mod_pos` and `.format()` so the AST contains zero `/`, `//`, `%`, `assert`, or floating-point operations.
