# Changelog

## Version 1.0.6
- **Build Record Provenance (Post-Release Review Repair):**
  - Updated `RUN_RECORD.md` and historical `CHANGELOG.md` audit notes (`v1.0.3` through `v1.0.5`) so that no entry falsely claims an earlier multi-engine mismatch was already closed on deposit; `RUN_RECORD.md` now records the single deterministic `pdflatex` (`pdfTeX-1.40.24`) candidate build and explicitly requires any downstream re-typesetting step to update the engine, Producer, byte count, and SHA-256 digest together.
- **Literature Attribution, Abstract Concision, and Scope Precision:**
  - Removed the secondary "as quoted in" citation of El Zein--Shreif (2025) from Section 1 and expanded the bibliography to 7 directly verified primary references by adding Caro--Hansberg (2017), Bartolo--Borg--Scicluna (2025), and Exoo--Jajcay (2013) (for the Moore bound).
  - Tightened the Abstract below 200 words and replaced every occurrence of "universal" in the Abstract, section headings, theorem titles, and Section 7 with explicit scope statements.
  - Standardized the AI-use disclosure as the exact unnumbered `\paragraph{Use of AI tools.}` immediately before References.
- **Table 1, Section 7 Quantitative Targets, Verifier Label, and Metadata:**
  - Clarified in the Table 1 caption that the first four rows report exact $\mathrm{nfvs}(G)$ values on finite graphs while the fifth row reports the lower bound on $\iota(G, P_{26})$ for the $k = 26$ cubic family.
  - Added quantitative coordinates in Section 7 Open Question 3 (lower end $\beta/m \approx 1/(k+4)$ at $k = 9, 15, 25$, where no violation is exhibited; the cubic failure family $\beta/m > 1/3$ applies only for $k \ge 26$), and the Moore-scale integer slack target $\delta \ge 1269$ ($\delta/m \approx 3.44\%$) at $m = 36861$ in the Decisive step.
  - Renamed the verifier stdout token `k26_m3000_smin=201` to `k26_m3000_arith_smin=201` (with a matching note in `README.md` and Section 6) so the arithmetic-only nature of the $m = 3000$ check is explicit in stdout.
  - Added the Version 1.0.5 Zenodo DOI (`10.5281/zenodo.25865610`) to `CITATION.cff` `identifiers` and bumped version strings to `1.0.6`.

## Version 1.0.5
- **Build Record Audit Note:**
  - Post-release review of the deposited v1.0.5 archive (`10.5281/zenodo.25865610`) found that downstream release re-typesetting overwrote the candidate PDF byte count and SHA-256 in `RUN_RECORD.md` without updating the candidate engine line, leaving a two-engine contradiction; provenance rules and historical changelog notes were corrected in Version 1.0.6.
- **Exhaustive $C_{11}$ Verification & Section 7 Clarity:**
  - Upgraded `verify_pk_isolation_sharp_bounds.py` (`CHECK 4`) so that $\iota(C_{11}, P_k)$ for $k \in \{9, 10, 11, 12, 13\}$ is computed by exhaustive DFS path search (empty set first, then every singleton $v \in V(C_{11})$) rather than formula substitution, preserving pure-integer AST invariants (`floats=0, asserts=0, truedivs=0, imports=['sys']`).
  - Added the full exact $C_{11}$ values ($\iota(C_{11}, P_k) = 1$ for $k \in \{9, 10, 11\}$ and $0$ for all $k \ge 12$) directly in Section 7 Open Question 2.
- **Metadata:**
  - Added the Version 1.0.4 Zenodo DOI (`10.5281/zenodo.25859142`) to `CITATION.cff` `identifiers` and bumped version strings to `1.0.5`.

## Version 1.0.4
- **Build Record Audit Note:**
  - Post-release review of the deposited v1.0.4 archive (`10.5281/zenodo.25859142`) identified a build-engine mismatch in `RUN_RECORD.md` and a stale candidate byte count in `CHANGELOG.md` after downstream release re-typesetting.
- **Section 5 (Cyclomatic Proof & Sparse Regime):**
  - Closed the $\Delta c \le \deg(v) - 2$ justification in the proof of Theorem 5.1(a) (the two cycle neighbors of $v$ remain connected in $G_i - v$ through the rest of $C$, so at most $\deg(v) - 1$ components of $G_i - v$ meet $N(v)$).
  - Stated the equivalent cyclomatic upper bound $\beta \le \frac{m}{k+4} - \frac{1}{k-4}$ directly in Theorem 5.1(b) and Section 7 Open Question 3.
  - Clarified in Theorem 5.1(c) that $H \circ C_{k+3}$ is bridge-attached rather than the standard corona join.
- **Abstract, Section 2, Section 7, References, and Metadata:**
  - Clarified in the Abstract that the density coefficient is uniquely maximized at $d = 3$, yielding $15\,\iota(G, P_k) \ge m + 3$.
  - Recorded the exact values $\iota(C_{11}, P_k) = 1$ ($k \in \{9, 10, 11\}$) and $\iota(C_{11}, P_k) = 0$ ($k \ge 12$) in Theorem 2.1(d) and Section 7 Open Question 2, and added explicit $C_{11}$ structure verification to `verify_pk_isolation_sharp_bounds.py`.
  - Added Crossref DOI `10.1007/s00373-025-02946-1` to El Zein--Shreif (2025) in References, and added the v1.0.3 Zenodo DOI (`10.5281/zenodo.25858024`) to `CITATION.cff` `identifiers`.

## Version 1.0.3
- **Build Record Audit Note:**
  - Post-release review of the deposited v1.0.3 archive flagged a build-engine mismatch in `RUN_RECORD.md` after downstream release re-typesetting.
- **Section 2 (Unconditional Subdivided-Cubic Bound & Sharpened Asymptotic Bracket):**
  - Closed the $c = 0$ case in Remark 2.2 ($A = V$ and $|N[v]| \le 4$ yield $s \ge n/4 = 5N/8 > (N/2 + 1)/3 = \beta/3$ since $15N > 4N + 8$ for all $N \ge 4$), establishing $s \ge \lceil \beta/3 \rceil$ unconditionally for every neighborhood feedback vertex set of a subdivided cubic graph.
  - Replaced the unverified external dependence on the El Zein--Shreif (2025) exceptional-graph list in Theorem 2.1(d) with a direct, exception-free monotonicity proof from Shreif's $k = 8$ theorem (`arXiv:2612.48394v1`), sharpening the unconditional asymptotic bracket from $[1/15, 1/4]$ to $[1/15, 1/6]$.
  - Elevated the two-sided asymptotic bracket $1/15 \le \liminf \le \limsup \le 1/6$ into the Abstract, the Key idea summary box, and Section 7.
- **Section 1, Table 1, Section 6, and Verifier:**
  - Added the even-$n$ / multiple-of-3 edge-count remark in Example 1.1 and added the subdivided Petersen graph ($n=25, m=30, g=10, \mathrm{nfvs}=2=\lceil\beta/3\rceil$) as a row in Table 1.
  - Narrowed the Section 6 description of the non-regular slack check and added the 99-case integer check of $15N > 4N + 8$ ($N \in \{4, 6, \dots, 200\}$) to `verify_pk_isolation_sharp_bounds.py`.
  - Updated `CITATION.cff` with the v1.0.2 Zenodo DOI (`10.5281/zenodo.25856505`).

## Version 1.0.2
- Added the $k \ge 4$ hypothesis and prior-art search scope in Section 1, replaced the heuristic deletion remark in Remark 2.2 with the exact general non-regular slack identity, strengthened Theorem 2.1(d) to a $\liminf$/$\limsup$ bracket, added forest equality witness and spider order-sharpness clarifications in Sections 3--4, and extended the verifier with subdivided Petersen, non-regular slack, and $k = 25$ slack-equivalence checks.

## Version 1.0.1
- Replaced the unobtainable $n=2000$ example with the Moore-bound lower bound $n \ge 24{,}574$, lowered the girth hypothesis to $g \ge k$, reframed the cyclomatic result as a sufficient criterion, strengthened charging proofs in Theorems 3.1 and 5.1, added fail-closed CLI exit code 2, and bundled the compiled PDF inside the archive.
