# Version 1.0.4 (2027-01-01)

- **Theorem 4 proof sketch threshold (post-release review):** Corrected the sufficient threshold for $\epsilon_k < 1/2$ in the last sentence of the proof sketch of Theorem 4 from $k \ge 53$ (where $\epsilon_{53} \approx 0.891 < 1$ only) to $k \ge 57$ (where $\epsilon_{57} \approx 0.494 < 1/2$ and $\epsilon_k$ is decreasing thereafter). Theorem 4 itself and all other results are unchanged.

# Changelog

## 1.0.3 (2027-01-01)

Revision addressing bibliographic attribution and proof-derivation review items:

- **Bibliography & author-name correction (Critical):** Corrected the final author of Yan et al. (arXiv:2612.47133v1) to `C. H. Lee` / `Ching Hua Lee` (fixing the erroneous initials and given name) in both `main.tex` and the verifier header. Replaced the erroneous Iyer reference with the exact citation from Yan et al. Appendix B.1: G. Iyer, *Markov chains: Introduction*, Carnegie Mellon University, 21-326 course notes, 2025, Examples 15 and 20 (`https://www.math.cmu.edu/~gautam/c/2025-326/notes/markov1.html`).
- **Theorem 3 moderate regime:** Explicitly handled the trivial case $n=1$ ($T=1$) and the degenerate coordinate $c_u=0$ (read $E^{\mathrm{Pois}}_u$ as the sure event since $F(x)=y$ deterministically). Corrected the pair union-bound expectation constant from $\mathbb{E}[T]\le 1+\frac{384}{5}(\ln n+1)$ to $\mathbb{E}[T]\le 2+\frac{384}{5}(2\ln n+1)=O(k\log k)$ (from $\mathbb{P}(T>t)\le\binom{n}{2}(1-\delta)^t$). Noted that in the 2-phase schedule the moderate-regime pair contraction applies after the first $k+2$ blocks.
- **Theorem 4 dust tail & mixing regime:** Added the explicit bound $p_1 t_* = (2ek^2)^{1/k}/(8e) \le 1/(2e)$ (since $2ek^2 \le 4^k$ for $k\ge 4$), giving $e^{-p_1 t_*} > 0.83$ and $mq \ge 2k e^{-p_1 t_*} > k$ (removing the tautological $e^{2.69}$ comparison). Restricted the mixing lower bound $\mathbb{P}^t(0,0)\ge(1-\epsilon_k)^t$ to the regime $\epsilon_k < 1/2$ (in particular $k\ge 57$). Noted the $L\to\infty$ limit kernel duel win probability $1/(1+(p_x/p_y)^{c_x})$.
- **Theorem 1 proof:** Explicitly noted the deterministic $c=0$ term ($F(x)=y$) satisfying the block-swap identity, and clarified why off-diagonal dominance over $L=0$ holds ($c_x=0$ moves persist for all $L$ and $c_x\ge 1$ duel wins only add mass).
- **Theorem 2 & verification table:** Extended Theorem 2's statement to $u\in[0,1]$ (endpoints coalesce deterministically in one step) and clarified the verification table label to `block sums = 1`.
- **Metadata & formatting:** Formatted the header DOI links with standard monospace text, updated `CITATION.cff` (moved prior DOI `10.5281/zenodo.25849262` under `identifiers:`, omitted unminted top-level `doi:`), and kept all standing keywords first in matching order.

## 1.0.2 (2027-01-01)

Revision addressing post-release review findings:

- **Bibliography & prior attribution (Required 1):** Added a formal `\begin{thebibliography}` citing Yan et al. (arXiv:2612.47133v1, 2026), Propp & Wilson (1996), Fill (1998), Nacu & Peres (2005), and Iyer (2025). Clarified in Section 1 that Yan et al. (Appendix B.1, citing Iyer 2025) already noted the classical $k^2$ Gambler's-Ruin walk on a known two-label alphabet; our contribution embeds a height-$c_x$ duel inside a $q_k$-reversible CFTP map on an unknown countable alphabet.
- **Theorem 3 moderate regime (Required 2):** Added the explicit union bound proving $\mathbb{P}(J_k \ge n/96) \ge 3/4$ for $n \le (8k)^k$, noted independence of the $J_k^{(j)}$ copies defining $L$ from $W_{\mathrm{blk}}$ and the duel stream, fixed $(c_x, c_z)$ before conditioning on $N_\cdot(y)$ for $y \notin \{x,z\}$, and separated $y \in \{x,z\}$ ($n=2$ via Theorem 2; for $n \ge 3$, $\mathbb{P}(y \notin \{x,z\}) = 1 - 2/n \ge 1/3$, updating the uniform pair-contraction bound to $\delta \ge 5/384$ and $\mathbb{E}[T] \le 1 + \frac{384}{5}(\ln n + 1)$).
- **Theorem 4 dust bound & coalescence lower bound (Required 3):** Added the explicit Poisson/Stirling derivation of $\mathbb{P}(\tau_{\mathrm{dust}} > t_*) \le e^{-k}$ ($k \ge 4$), replaced the mixing-only lower bound with a pair-tracking $(X_t, Y_t)$ argument using $\min(T_{\mathrm{esc}}, T_{\mathrm{hit}})$ yielding $\mathbb{E}[T] = \Omega(\min((e/2)^k, e^{k/(2e)}/k^2))$, and separated the mixing lower bound. Noted that $\epsilon_k$ first drops below $1$ at $k = 53$ ($\epsilon_{53} \approx 0.891$).
- **Theorem 1 zero-mass labels, random $L$, & Wald accounting (Required 4):** Handled $p_x = 0 < p_y$ and symmetric $p_y = 0$, stated conditional reversibility for independent random $L$, and cited Yan et al. Equation 6 ($\mathbb{E}[N] = \mu_k \mathbb{E}[T]$) for per-map cost accounting $\mu_k + \mathbb{E}[L]$.
- **Verifier updates (Required 5 & Recommended 4):** Fixed stale header comments (`1<=r<=8, 0<=a<=b<=8`, `u in {1/5,2/5,1/2}` at `L=2*k*k`), removed an internal tag from line 1, added strict CLI validation (invalid flags exit `2`), and extended `exact_detailed_balance_scaled` to a general-$n$ layer DP covering 4-label (`p4321`) and zero-mass (`p110`) laws plus the `5/384` arithmetic check.
- **Additional refinements (Recommended 1–3 & Optional 1–3):** Noted the $k \ge 53$ threshold for $\epsilon_k < 1$, noted in the abstract that general-$p$ $\mathrm{poly}(k)\cdot\mu_k(p)$ remains open, added Wald accounting to the 2-phase Phase-2 tail, added footnotes on script scope and $M_k = 1536k^2$, and expanded open questions to mention adaptive duel lengths.

## 1.0.1 (2026-12-31)

- Added formal abstract, corrected Theorem 3 large-support image-size argument and moderate exit-probability bound, defined $\kappa_k, r_k$, scoped Theorem 4 to block-drawing CFTP samplers, removed unproved sharpness claims, and updated Section 4 table.
