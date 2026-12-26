# Pancake $f(20) \ge 23$ Admissible Wasted-Flip Budget & Witness Certificate

## 1. Admissible Invariant & Budget Reduction
For any permutation $\pi = (\pi_0, \dots, \pi_{n-1}) \in S_n$, append sentinel $\pi_n = n+1$ and define the gap count
$$g(\pi) = \#\{i \in \{0, \dots, n-1\} : |\pi_i - \pi_{i+1}| \neq 1\}.$$
Applying prefix reversal `flip(k)` ($2 \le k \le n$) reverses $(\pi_0, \dots, \pi_{k-1})$ and changes only the boundary adjacency between index $k-1$ and index $k$, replacing $|\pi_{k-1} - \pi_k|$ with $|\pi_0 - \pi_k|$. Hence every flip changes $g(\pi)$ by $\Delta g \in \{-1, 0, +1\}$, and $g(\mathrm{id}) = 0$.

Consequently, any sorting sequence of length $L$ starting from gap $g$ has a **wasted-flip budget** $B = L - g \ge 0$ where:
- a $-1$-gap flip consumes `0` units of $B$,
- a $0$-gap flip consumes `1` unit of $B$,
- a $+1$-gap flip consumes `2` units of $B$.

Moreover, at any state with $B = 0$ and $g > 0$, only flips with $\Delta g = -1$ (`k` at an existing gap boundary satisfying $|\pi_0 - \pi_k| = 1$) can preserve feasibility.

## 2. Verified `d = 23` Witnesses (`gap = 20`, `B <= 2` Exhaustively Refuted)
Running exact depth-first search over all sequences within budget $B \le 2$ (`L <= 22`) in pure Python (`witnesses/verify_pancake_f20_20261201.py`, zero third-party dependencies, `15.83s`) terminates with zero sorting sequences for all five `gap = 20` witnesses `W20_0..W20_4`:
- `W20_0 = [4,6,2,5,1,3,7,9,13,11,8,12,10,14,16,20,18,15,19,17]`
- `W20_1 = [1,7,5,3,6,4,2,8,14,12,10,13,11,9,15,17,19,16,20,18]`
- `W20_2 = [1,7,5,3,6,4,2,8,14,12,10,13,11,9,15,20,17,19,16,18]`
- `W20_3 = [1,7,5,3,6,4,2,8,14,12,10,13,11,9,15,20,18,16,19,17]`
- `W20_4 = [1,7,5,3,6,4,2,8,14,12,10,13,11,9,15,18,20,16,19,17]`

Each `W20_i` also admits an explicit `23`-flip sorting sequence verified in `witnesses/witnesses_pancake_f20.json`, establishing $d(\mathrm{W20}_i) = 23$ and thus $f(20) \ge 23$.
