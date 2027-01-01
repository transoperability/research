# Changelog

## Version 1.0.3
- **Post-Release Review Repairs & Strengthenings:**
  - **One-Hash Proposition (Proposition 2.4) & Open Frontier Repair:** Following post-release review, added Proposition 2.4 (*One hash suffices*) showing that fixing a single uniform hash $h:[n]\to\{0,\dots,2^\mu-1\}$ with $\mu=\lceil\log_2(4s/(\delta\varepsilon))\rceil$ and decoding $h(i)$ once estimates $\mathrm{Inf}_i(f)$ to error $\delta$ with probability $\ge 1-\varepsilon$ using only $\mu+1$ queries to $g$ in total and $2\lceil 2\delta^{-2}\ln(4/\varepsilon)\rceil$ queries to $f$. Replaced Open Question 1, the Section 6 Decisive step, and the Key idea *limit left* sentence accordingly to ask for the optimal total number of $g$-queries (and moved the Richardson second-moment caveat cleanly into the Decisive step).
  - **Coordinate-Hashing Boundary & Exact Fourier Bias Identity (Theorem 2.2, Remark 2.3):** Closed the $s \le \delta/2$ boundary in Theorem 2.2 (outputting $0$ with $0$ queries when $s \le \delta/2$, and defining $m := \max\{0, \lceil\log_2(2s/\delta)\rceil\}$ with $m := 0$ if $s = 0$), noted $M = 0$ inheritance from Theorem 2.1(d) in the conditional approximate-oracle coupling, and added Remark 2.3 proving the exact Fourier identity for coordinate-hashing bias with $q = 1 - 2/B$.
  - **Global Integer Optimality Tail Proof (Theorem 3.2(a)):** Closed the global integer optimality certification for $L \in \{3,4,5,6,8,10\}$ by proving $w \le L+1$ is infeasible and $w \ge L+13$ satisfies $N_{\mathrm{coord}} > 2K(2L+13)$, exceeding the piecewise-schedule value at all six $L$ (listing all six exact optima including $L=4$: $444$ and $L=6$: $2{,}329$), leaving $w \in [L+2, L+12]$ exhaustively certified in Section 5.
  - **Scope & Precision Polish:** Aligned the abstract with the explicit conditional interfaces, added the low-case premise ($\mathrm{MaxInf}(f) \le \eta/k$, $k \ge 16$) to the Theorem 3.1(a) baseline comparison, reported exact $\delta$-sharp integer ceilings ($7{,}175$ and $70{,}623$) in Table 1 with centi-rounded upper bounds noted in the caption, and clarified per-$\ln(2/\varepsilon)$ scaling in Section 6 *Start here*.
  - **Verifier & Metadata:** Extended `verify_bao_de_kannan_2612_48966_max_influence.py` with exact pure-integer verification of Remark 2.3 ($2{,}304$ cases, $0$ violations), per-hash hybrid bounds for Proposition 2.4 ($3{,}072$ cases, $0$ violations), one-hash bucket bounds, exact $\delta$-sharp ceilings, and the $w \ge L+13$ tail exclusion. Added the v1.0.2 Zenodo DOI (`10.5281/zenodo.25856485`) to `CITATION.cff` under `identifiers:`.

## Version 1.0.2
- **Title, Metadata, and Post-Release Review Repairs:**
  - Updated the title across the manuscript, PDF metadata, `README.md`, and `CITATION.cff` to *Sharper Query Bounds and Exponent Collapse for Maximum Boolean Influence* following post-release review, removing any implication of proved optimality.
  - Corrected the Key idea coordinate-oracle count factor direction to $(4/\delta)^{12}$ via $d = \lceil 2s/\delta\rceil$ and removed an extraneous database name from the Section 1 prior-art sentence.
  - Added the v1.0.1 Zenodo DOI (`10.5281/zenodo.25853872`) to `CITATION.cff` under `identifiers:`.
- **Section 2 (Coordinate-Hashing Estimator, $\delta$-Sharp Bernstein Constant, and Conditional Interface):**
  - Added Theorem 2.2 (Coordinate-Hashing Influence Estimator), sharpened Theorem 2.1(b) with $C(\delta,\delta/s) \le 121/10$ ($\le 7.18$ for $\delta \le 1/10$, $27/4$ limit), and scoped Theorem 2.1(d) as a conditional deterministic approximate-oracle interface with $M=0$ handling and $\ln(4M/\varepsilon_{\mathrm{est}})$ separation.
- **Section 3 (Self-Contained Adaptive Tester & Conditional Priority-Partition Optima):**
  - Defined $P_U$ and $X_j$ directly in Theorem 3.1, added the stopped-martingale line in the survival proof, scoped Theorem 3.2 to $\beta(s,w) \le 1/K$, and tightened part (a) to the piecewise schedule.

## Version 1.0.1
- Optimized the degree-free bias--variance split to $\rho = 1 - \delta/(3s)$ ($121/10$ Bernstein constant), added approximate-oracle coupling, completed the skip-free hitting-time and $k \ge 4$ adaptive tester proofs, proved the asymptotic priority-partition schedule $4K\log_2 K + O(K\log\log K)$, added the page-1 worked example and Open Frontier, and bundled the compiled PDF inside the archive.
