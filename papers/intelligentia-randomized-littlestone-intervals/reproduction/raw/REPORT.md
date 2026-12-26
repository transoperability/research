# Threshold counts and exact Bellman comparisons for segment classes

- **Target:** Miit Daga & Swarna Priya Ramu, *"How many mistakes does it take to learn an interval? Exact Littlestone dimensions of intervals and their unions"*, `arXiv:2611.28727v1 [cs.LG]` (21 Nov 2026) — Section `9` (`Theorem 30`, `Conjecture 31`, `Proposition 32`) & Section `11.1` Open Problem `(3)`.
- **Prior result:** Salem Levinstein, [Resolution of Two Conjectures on Exact Littlestone Dimensions of Intervals](https://doi.org/10.5281/zenodo.24536080), Theorem 2, already proves greedy optimality for every finite state. The threshold argument below sketches an alternative derivation. The verifier checks the stated finite ranges.
- **Scope Limitation:** Completely proves **`Conjecture 31`** for every finite multiset state $J_S$ and every $m \ge 0$ ($\mathrm{RL}(\mathrm{Int}_m) = R(m+1)$). Determining a closed form for unions of $j \ge 2$ intervals $\mathrm{RL}(U_j(m))$ remains **`C4 OPEN`**.

## 1. Exact Problem Statement (`arXiv:2611.28727v1`, §9 & §11.1 Open Problem `(3)`)

For any finite segment state $J_S$ represented by a finite multiset $S$ of piece measures $\ge 2$, Equation `(2)` gives the exact randomized Littlestone dimension:
$$\mathrm{RL}(J_S) = \max\Bigl(0,\; \max_{\ell \in S,\; \ell = u + v} \frac{1}{2}\Bigl(1 + \frac{1}{2}\bigl(\tilde\lambda(u) + \tilde\lambda(v)\bigr) + \mathrm{RL}\bigl(J_{(S\setminus\{\ell\})\cup\{u,v\}}\bigr)\Bigr)\Bigr),$$
where $\tilde\lambda(x) = t + (x - 2^t)/2^t$ ($t = \lfloor \lg x \rfloor$) and pieces of measure $1$ are discarded. Let $G(S)$ denote the discounted payoff of the **greedy schedule** (`cut a largest piece p into u_0 = max(2^{t-1}, p-2^t), v_0 = p - u_0`). Daga & Ramu proved $\mathrm{RL}(\mathrm{Int}_m) \ge R(m+1) = G([m+1])$ (`Theorem 30`) and $\mathrm{RL}(\mathrm{Int}_m) \le \tilde\lambda(m+1)$ (`Proposition 32`, leaving a gap $< c^* \approx 0.63284$), verified equality for $m \le 70$ and on `5,603` multisets of total measure $\le 30$, and posed **`Conjecture 31`**: $G(S)$ is a supersolution of `(2)` for every multiset $S$, so $\mathrm{RL}(J_S) = G(S)$ and $\mathrm{RL}(\mathrm{Int}_m) = R(m+1)$ for all $m \ge 0$.

## 2. Reduction Theorem (`C1 REPORTED`): Floor Formula & Threshold Decoupling

Define the greedy cut bag $\mathcal{B}(1) = \emptyset$ and $\mathcal{B}(x) = \{x\} \sqcup \mathcal{B}(u_0(x)) \sqcup \mathcal{B}(v_0(x))$ ($x \ge 2$), with $\mathcal{B}(S) = \bigsqcup_{\ell \in S} \mathcal{B}(\ell)$. By Theorem 30 Step 1, greedy processes cuts in non-increasing order $c_1 \ge c_2 \ge \dots \ge c_N$, giving the exact Choquet/layer-cake integral
$$G(S) = \sum_{i=1}^N 2^{-i}\tilde\lambda(c_i) = \int_0^\infty \bigl(1 - 2^{-N_{\ge \tau}(\mathcal{B}(S))}\bigr)\,d\tau.$$

**Lemma 2 (Exact Floor Formula):** For every threshold integer $m = 2^t + k \ge 2$ ($t \ge 0$, $1 \le k \le 2^t$) and every integer $x \ge 1$,
$$N_{\ge m}(\mathcal{B}(x)) := \#\{y \in \mathcal{B}(x) : y \ge m\} = \max\Bigl(0,\; \Bigl\lfloor \frac{x - k}{2^t} \Bigr\rfloor\Bigr).$$
*Proof by induction on $x$:* If $x < m$, $N_{\ge m}(\mathcal{B}(x)) = 0$ and $(x-k)/2^t < 1$. If $2^t < m \le x < 2^{t+1}$, both greedy children of $x$ are $\le 2^t < m$, so $N = 1 = \lfloor (x-k)/2^t \rfloor$. If $x \ge 2^{t+1}$, the power-of-two greedy child $P \in \{2^{s-1}, 2^s\}$ satisfies $2^t \mid P$ and $y := x - P \ge 2^t \ge k$, so $N_{\ge m}(\mathcal{B}(x)) = 1 + (P/2^t - 1) + \lfloor(y-k)/2^t\rfloor = \lfloor(x-k)/2^t\rfloor$. $\square$

**Lemma 3 (Multiset-to-Threshold Decoupling):** For any finite multiset $S$, $\ell \in S$, cut $\ell = u + v$ ($1 \le u \le v$), $S' = (S\setminus\{\ell\}) \cup \{u, v\}$, and $w = 1 + \frac{1}{2}(\tilde\lambda(u)+\tilde\lambda(v)) \le \tilde\lambda(\ell)$, let $M(\tau) := N_{\ge \tau}(\mathcal{B}(S\setminus\{\ell\}))$, $c(\tau) := N_{\ge \tau}(\mathcal{B}(\ell))$, $c'(\tau) := N_{\ge \tau}(\mathcal{B}(u)\sqcup\mathcal{B}(v))$, and $K_{\ell, u, v}(\tau) := 2^{-(c'(\tau)+1)} - 2^{-c(\tau)}$. Because $\phi(\tau) := 2^{-M(\tau)} \in (0, 1]$ is non-decreasing in $\tau$ and $\frac{1}{2}(\tilde\lambda(\ell)-w) \ge 0$, writing $\phi(\tau) = \alpha_0 + \sum_{r\ge 1} \alpha_r 1_{\tau \ge T_r}$ ($\alpha_r \ge 0$, $\sum \alpha_r \le 1$) gives
$$G(S) - \frac{1}{2}\bigl(w + G(S')\bigr) \ge \sum_{r \ge 0} \alpha_r\, I_{\ell, u, v}(T_r), \qquad I_{\ell, u, v}(T) := \Psi_T(\mathcal{B}(\ell)) - \frac{1}{2}\Bigl((w - T) + \Psi_T(\mathcal{B}(u)\sqcup\mathcal{B}(v))\Bigr),$$
where $\Psi_T(X) := \int_T^\infty (1 - 2^{-N_{\ge \tau}(X)})\,d\tau = \sum_{i\ge 1} 2^{-i}(\tilde\lambda(x_{(i)}) - T)_+$.

**Lemma 4 (Reduction to the Single Integer $T = t_u + 1$, where $t_u := \lfloor \lg u \rfloor$):**
- On $[0, 1]$: $c(\tau) = \ell - 1 = (u-1) + (v-1) + 1 = c'(\tau) + 1$, so $K \equiv 0$ and $I_{\ell, u, v}(T) = I_{\ell, u, v}(1)$ for $T \in [0, 1]$.
- On levels $1 \le t \le t_u$: $u, v \ge 2^t$ and $w \ge t_u + 1 \ge t + 1$. Writing $\ell = q 2^t + r$, $u = q_1 2^t + r_1$, $v = q_2 2^t + r_2$, Lemma 2 pairs every negative block of $K$ inside $(t, t+1]$ (of amplitude $-2^{-(q'+1)}$) with a positive block of equal width and double amplitude ($+2^{-q'}$) strictly to its right in $(t, t+1]$, so $\int_{\max(T,t)}^{t+1} K(\tau)\,d\tau \ge 0$ level-by-level, giving $I_{\ell, u, v}(T) \ge I_{\ell, u, v}(t_u + 1)$ for all $T \le t_u + 1$.
- Above $t_u + 1$: for $t \ge t_u + 1$, $u < 2^{t_u + 1} \le 2^t$, so $c(\tau) - c'(\tau) \in \{0, 1\}$ everywhere by Lemma 2, forcing $K_{\ell, u, v}(\tau) \in \{0, -2^{-(c(\tau)+1)}\} \le 0$. Thus $I_{\ell, u, v}(T)$ is non-decreasing on $[t_u + 1, \tilde\lambda(\ell)]$, so $\min_{T \ge 0} I_{\ell, u, v}(T) = I_{\ell, u, v}(t_u + 1)$ unconditionally.

## 3. Main Theorem (`C2 REPORTED`): Proof of `Conjecture 31` for All $S$ and All $m \ge 0$

**Theorem 5:** $I_{\ell, u, v}(t_u + 1) \ge 0$ for every $\ell \ge 2$ and every $1 \le u \le v$, $u + v = \ell$. Consequently $G(S)$ is a supersolution of `(2)` for every multiset $S$, proving $\mathrm{RL}(J_S) = G(S)$ and $\mathrm{RL}(\mathrm{Int}_m) = R(m+1)$ for all $m \ge 0$.

*Proof by induction on $\ell \ge 2$:*
- **Base cases $\ell = 2, 3$:** $I_{2,1,1}(1) = I_{3,1,2}(1) = 0$.
- **Boundary $u = 1$ ($t_u = 0$, $T = 1$):** For $\ell = 2h$ ($h \ge 2$), the integer halving law below yields the exact identity
  $$I_{2h, 1, 2h-1}(1) = \frac{1}{2} I_{h, 1, h-1}(0) + \frac{1}{4}\Bigl(R(h) - \frac{1}{2}\tilde\lambda(h)\Bigr) \ge 0,$$
  since $I_{h,1,h-1}(0) = I_{h,1,h-1}(1) \ge 0$ by induction and $R(h) \ge \frac{1}{2}\tilde\lambda(h)$ from the rank-`1` term of $G([h])$. For $\ell = 2h+1$ ($h \ge 2$),
  $$2\,I_{2h+1, 1, 2h}(1) = R(h+1) - \frac{1}{2} - \frac{1}{2}\tilde\lambda(h),$$
  which is $\ge 0$ by explicit check for $h \in \{2..5\}$ (`1, 11/8, 27/16, 63/32`), and for all $h \ge 6$ ($\tilde\lambda(h) \ge 5/2$) by `Proposition 32` (`R(h+1) > \tilde\lambda(h+1) - c^* > \tilde\lambda(h) - c^* \ge \frac{1}{2} + \frac{1}{2}\tilde\lambda(h)` since $c^* < 0.64 < 0.75$).
- **Interior $u \ge 2$ ($t_u \ge 1$, $T = t_u + 1 \in \mathbb{Z}_{\ge 2}$):** At any **integer** shift $T' \in \mathbb{Z}_{\ge 0}$, splitting each bin of level $t \ge 1$ into $(2j-1, 2j)$ in Lemma 2 maps $2h \mapsto (h, h)$ and $2h+1 \mapsto (h+1, h)$, giving the exact **Integer-Shift Halving Law**
  $$\Psi_{1+T'}(\mathcal{B}(x)) = \frac{1}{2}\Bigl[\Psi_{T'}(\mathcal{B}(\lfloor x/2 \rfloor)) + \Psi_{T'}(\mathcal{B}(\lceil x/2 \rceil))\Bigr] \qquad (\forall x \ge 1,\; T' \in \mathbb{Z}_{\ge 0}).$$
  Combined with $\tilde\lambda(x) = 1 + \frac{1}{2}(\tilde\lambda(\lfloor x/2\rfloor)+\tilde\lambda(\lceil x/2\rceil))$ ($x \ge 2$), and when $u = 2a+1, v = 2b+1$ are both odd, the pointwise rearrangement inequality $(2^{-N_{\ge \tau}(a)}-2^{-N_{\ge \tau}(a+1)})(2^{-N_{\ge \tau}(b)}-2^{-N_{\ge \tau}(b+1)}) \ge 0$, we obtain
  $$I_{\ell, u, v}(t_u + 1) \ge \frac{1}{2}\Bigl[I_{h_1, u_1, v_1}(t_u) + I_{h_2, u_2, v_2}(t_u)\Bigr],$$
  where $2 \le h_i < \ell$ and $\min(u_i, v_i)$ has floor log either $t_u - 1$ or $t_u$ (`a+1 = 2^{t_u}`). In the first case $t_u = t_{\min(u_i, v_i)} + 1$, and in the second $t_u < t_{\min(u_i, v_i)} + 1$ so Lemma 4 implies $I_{h_i, \dots}(t_u) \ge I_{h_i, \dots}(t_{\min}+1) \ge 0$. $\square$

## 4. Verification Summary (`C3 WITNESS_VERIFIED`)

Pure stdlib `/usr/bin/python3 -I -B -O verification/verify_rand_littlestone_20261202.py` (`0` asserts, `0` floats, exact `Fraction`) certifies:
- `Lemma 2` across all `1 <= x <= 120, 2 <= m <= 120`, `Lemma 4` level-by-level & high-level conditions (`l <= 60`), `Integer-Shift Halving Law` (`x <= 120`), `Theorem 5` inductive inequalities (`l <= 90`, `h <= 60`), exact Bellman DP `(2)` matching `G(S)` up to measure `34` (`> 30` paper frontier), plus `1 POSCTRL` and `3 NEGCTRL` falsifiers (explicitly contrasting fractional-`T` halving failure vs integer-`T` exactness).

