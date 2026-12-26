# Changelog

## 1.0.6 (December 2026)
- Corrected Section 7 stratification display: defined $\mathcal{E}_{2k}$, removed undefined $\mathcal{B}_{2k}$ and $\mathcal{Z}_{2k}^{\mathrm{par}}$, and replaced the erroneous general parallelotope lower bound with the exact limit statement for $\{P(Z_{2k}(\varepsilon)) : 0 < \varepsilon \ll 1\}$.
- Expanded equality-propagation step in Theorem 5.1 and slack-vanishing step in Theorem 3.1.
- Added Zenodo DOI `10.5281/zenodo.25404637` for `Jung26Odd` and Schoenberg's 1938 Trans. AMS primary reference in `Sch40`.
- Cleaned `pdfkeywords`, unified archive manifest filename as `SHA256SUMS.txt`, and corrected inertia tuple ordering `(n_+, n_0, n_-) = (2, 0, 4)` in `RUN_RECORD.md`.

## 1.0.5 (2026-12-24)

- Following post-release review of Version 1.0.4 (`doi:10.5281/zenodo.25586201`):
  - Corrected Section 1 (Introduction, second sentence): replaced the false general-$n$ claim that every 2-dimensional coordinate projection-area matrix $P(K)$ belongs to $\mathrm{Lor}_n^{++}$ with the exact Alexandrov--Fenchel statement for codimension-two coordinate projection-volume matrices $M_{ij}$, noted that $n=4$ index complementation preserves the signature ($P(K) \in \mathrm{Lor}_4^{++}$, cited in Proposition 5.2(i)), and exhibited the explicit $\mathbb{R}^6$ counterexample $K$ with $P_{ij}(K) \in \{1/2, 1\}$ and $n_+(P(K)) = 2$ (certified in Suite 11 of `verify_evencycle_rigidity.py`).
  - Scoped Remark 6.2 (title and first sentence) to $k = 3$ ($\mathbb{R}^6$), noting that $k = 2$ ($\dim K = 2$) obeys $P(K) \in \mathrm{Ptol}_4$ by Proposition 5.2(i).
  - Clarified the unordered-triple counting convention (`6` unordered triples; `12` ordered pairs) in Proposition 5.2(ii) and connected the $n = 4$ Lorentzian ceiling on $R_m^{(4)}(P(K))$ to Remark 5.3.
  - Added Huang--Huh--Michalek--Wang--Wang (`arXiv:2505.08881`) and `doi:10.5281/zenodo.25546543` for `Jung26Ptol` in the bibliography, cleaned `pdfkeywords`, unified the checksum manifest as `SHA256SUMS.txt`, and removed the duplicate DOI line in `README.md`.

## 1.0.4 (2026-12-24)

- Following post-release review of Version 1.0.3 (`doi:10.5281/zenodo.25554567`):
  - Removed the false claim that every flat convex body ($\dim K \le n - 1$) satisfies the triangle inequality $P(K) \in \mathcal{M}\mathrm{et}_n^{++}$ (and removed the corresponding unverified citation and flat-body tier inclusion $\mathcal{F}_{2k} \subseteq \mathcal{M}\mathrm{et}_{2k}^{++}$). Added an explicit $2$-dimensional zonotope in $\mathbb{R}^4$ with $P_{ij} > 0$ and $P_{01} = 1 > P_{02} + P_{21} = 3/100$.
  - Scoped Theorem 5.1 (and Abstract item 3 / Introduction bullet) to $2k$-point metric spaces $d \in \mathcal{M}\mathrm{et}_{2k}^{++}$ and added Proposition 5.2 proving that $\min_m R_m^{(2k)}(P(K)) \le \alpha + \alpha^{-1}$ holds for every $K \subset \mathbb{R}^4$ and every $2$-dimensional $K \subset \mathbb{R}^{2k}$ with $P(K) \in \mathrm{Sym}_{2k}^{++}$, while failing in $\mathbb{R}^6$ for an explicit $4$-dimensional zonotope $G = AB$ and its full-dimensional perturbation $[10^6 G \mid I_6]$ ($\alpha \approx 1.91573$, strict excess $+0.0003064 > 0$). Updated Open Question 2 accordingly.
  - Added the asymptotic behavior of $\theta(\alpha)$ as $\alpha \to 0, \infty$ in Section 2.
  - Extended `verify_evencycle_rigidity.py` with Suite 10 certifying the $\mathbb{R}^4$ and $\mathbb{R}^6$ counterexamples in pure rational arithmetic, fixed the Suite 8 even-$s$ printout label, and strengthened `--negative` mode to assert an inverted barrier on the computed $\mathbb{R}^6$ witness.
  - Cleaned PDF metadata keywords and updated package checksums and verification logs.

## 1.0.3 (2026-12-23)

- Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25527114`):
  - Corrected the entrywise square-root scaling identity in the proof of Theorem 4.1(a) to `H^{o 1/2} = D^{-1/2} H_tilde^{o 1/2} D^{-1/2}`.
  - Corrected the Ptolemy equality criterion in the proof of Theorem 4.1(c) to include the cyclic-order and collinear cases and explicitly ruled out collinearity using the unit Frobenius sphere (`||X_hat_i||_F = 1`).
  - Corrected the first-order expansion in the proof of Theorem 6.1(b) to `V_{ia} V_{jb} - V_{ib} V_{ja} = eps * (y_{a-j}^{(d)} - y_{b-j}^{(d)}) + O(eps^2)` (mod `2k`) and noted permutation invariance of the Gini sum under `a -> a - j`.
  - Added Suite 9 to `verify_evencycle_rigidity.py` verifying the exact shifted first-order expansion across `k in {2, 3, 4, 5}`.
  - Standardized page-1 header metadata, PDF keywords, `SHA256SUMS.txt`, and `RUN_RECORD.md`.

## 1.0.2 (2026-12-22)

- Following post-release review of Version 1.0.1, corrected the factor-of-two error in the discrete Fourier transform of `z^{(2k)}` in Theorem 6.1(a), clarified the signless incidence kernel in Section 1, stated `P(E) in Sym_{2k}^{++}` in Abstract item 2, and attributed Corollary 3.2 to Foertsch--Lytchak--Schroeder (IMRN 2007).
