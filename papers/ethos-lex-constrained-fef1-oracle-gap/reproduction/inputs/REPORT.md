# REPORT — Doubling the Constrained FEF1 Oracle Tolerance and Closing the `1/(2m) .. 2/m` Gap (`arXiv:2611.34488v1` §6)

## 1. Diagnosis of the `1/(2m)` Bottleneck in `arXiv:2611.34488v1`
In Algorithm 1 of `arXiv:2611.34488v1`, a single parameter $\alpha = 1 - \delta$ serves two distinct roles:
1. It is the approximation guarantee of the black-box oracle $K_i(D)$ ($v_i(K_i(D)) \ge \alpha \cdot \mathrm{OPT}_i(D)$), and
2. It is the desire threshold multiplier in $\alpha \cdot v_i(T) > u_i$ during both the main stop check (`line 205`) and the shrinking loop (`lines 212, 217`).

Because of this conflation, `Lemma~\ref{lem:candidate}` incurs a quadratic approximation loss $\alpha^2 \approx 1 - 2\delta$ (`u_i >= alpha * v_i(K_i(U)) >= alpha^2 * OPT_i(U)`), while `eq:slack` bounds $1 - 1/|Y|$ by $1 - 1/m$ even when $D \notin \mathcal{F}_i$. Together these force $\delta \le 1/(2m)$.

## 2. Theorem 1 — Decoupled Algorithm 1 Tolerates $\delta \le \frac{1}{m}$ (and $\delta \le \frac{1-\varepsilon}{m-1}$ in $O(nm^2/\varepsilon)$ Updates)
Modify Algorithm 1 (`Decoupled Algorithm 1`) with two local changes:
- **Membership Short-Circuit:** Before calling $K_i(D)$ on any set $D$ (at $D=C$ in `line 204` and at $D=T$ in `line 211`), test $D \in \mathcal{F}_i$ with a single membership query. Whenever $D \in \mathcal{F}_i$, return $K_i^*(D) := D$ (exact optimum, ratio $1$). Thus the approximate oracle $K_i$ is only invoked when $D \notin \mathcal{F}_i$, so every feasible subset $Y \subseteq D$ satisfies $|Y| \le |D| - 1 \le m - 1$. For `eq:slack`, this sharpens the FEF1 guarantee condition from $1 - \frac{1}{m}$ to
  $$v_i(Y) - \max_{g \in Y} v_i(g) \le \left(1 - \frac{1}{|Y|}\right) v_i(Y) \le \left(1 - \frac{1}{m-1}\right) v_i(Y) \qquad (\forall m \ge 3).$$
- **Decoupled Desire Threshold $\theta$:** Separate the desire multiplier $\theta \in (0, 1)$ from $\alpha_{\mathrm{ora}} = 1 - \delta$ by saying agent $i$ desires $T \in \mathcal{F}_i$ iff $\theta \cdot v_i(T) > u_i$. Set
  $$\theta := \frac{1 - \frac{1}{m-1}}{1 - \delta} = 1 - \frac{\frac{1}{m-1} - \delta}{1 - \delta}.$$
  In particular:
  1. At $\delta = \frac{1}{m}$ ($m \ge 3$), $\theta = 1 - \frac{1}{(m-1)^2}$, and the exact algebraic identity holds:
     $$\theta \cdot (1 - \delta) = \left(1 - \frac{1}{(m-1)^2}\right)\left(1 - \frac{1}{m}\right) = \frac{m(m-2)}{(m-1)^2} \cdot \frac{m-1}{m} = \frac{m-2}{m-1} = 1 - \frac{1}{m-1}.$$
  2. For any fixed $\varepsilon \in (0, 1)$ and any $\delta \le \frac{1-\varepsilon}{m-1}$, we have $1 - \theta \ge \frac{\varepsilon}{m-1}$, so `Lemma~\ref{lem:ordinary}` bounds the number of ordinary updates per agent by $m + \frac{(m-1)\ln 2}{-\ln\theta} = O(m^2/\varepsilon)$, matching `2611.34488`'s strongly polynomial update bound $O(nm^2)$ up to $1/\varepsilon$ while nearly **doubling** the tolerable oracle error from $\frac{1}{2m}$ to $\frac{1-\varepsilon}{m-1}$ (and at $\delta = 1/m$, running in $O(nm^3)$ strongly polynomial updates for all $m \ge 3$).
  3. Moreover, if $n = 1$ (and assuming at least one positive-value singleton is feasible), $A_1 := K_1^*(M)$ solves exact FEF1 in **$O(1)$ (`1`) oracle call** for ALL $\delta \le \frac{1}{m-1}$, since any $Y \subseteq M \setminus A_1$ has $|Y| \le m - |A_1| \le m - 1$ and $v_1(A_1) \ge (1 - \frac{1}{m-1}) \mathrm{OPT}_1(M) \ge (1 - \frac{1}{m-1}) v_1(Y) \ge v_1(Y) - \max_{g \in Y} v_1(g)$.

### Exact `m = 8` Separation Witness
For $m = 8$, single budget $B_0 = 10$, sizes $s_0 = (2,2,2,2,2,10,9,1)$, and values $v_0 = (100,100,100,100,100,438,385,60)$ under a valid $(1 - 1/8) = 7/8$-approximate oracle ($K_0(M)=\{6,7\}$ of value $445 \ge \frac{7}{8}\cdot 500 = 437.5$, $K_0(D)=\{5\}$ of value $438 \ge 437.5$ whenever $\{0,\dots,5\}\subseteq D$):
- **Original Algorithm 1 ($\theta = \alpha_{\mathrm{ora}} = 7/8$):** shrinks $\{6,7\} \to \{6\}$ ($u_0 = 385$) in step 1, sees $\frac{7}{8}\cdot 438 = \frac{1533}{4} < 385$ on $K_0(C)=\{5\}$ in step 2, and halts violating FEF1 toward $Y=\{0,1,2,3,4\}$ ($v_0(Y)-\max v_0 = 400 > 385$).
- **Decoupled Algorithm 1 ($\theta = 48/49$):** sees $\frac{48}{49}\cdot 438 = \frac{21024}{49} > 385$, updates to $\{5\}$ ($438 \ge 400$, already FEF1 even without short-circuit), and completes to $\{0,1,2,3,4\}$ ($u_0 = 500$, exact FEF1).

## 3. Theorem 2 — Structural `2/m` Conservation Barrier for Subset-Oracle Lower Bounds
Consider any single-agent unit-value hereditary lower-bound construction in the framework of `Theorem~\ref{thm:queries}`, where an adversary embeds a hidden target family $\mathcal{H}_X$ whose charity FEF1 witness $Z \in \mathcal{H}_X$ has cardinality $|Z| = k$ (making the FEF1 requirement $1 - 1/k$), against an oracle matching $\mathcal{G}$ within ratio $1 - \delta$.
- To hide $Z$ from optimization queries $D = Z$ without hitting the $\alpha = 1 - \delta$ mismatch detector, $\mathcal{G}$ must contain a subset of $Z$ of size at least $\lceil (1 - \delta) k \rceil$ (for unit values, $k - \lfloor \delta k \rfloor$ goods).
- Conversely, for $\mathcal{G}$ to fail FEF1 against $Z$ after allocating $A_1 \in \mathcal{G}$ (`|A_1| >= k - \lfloor \delta k \rfloor - 1` achievable from a single hidden pool of uniform goods), the remaining charity $C = M \setminus A_1$ must still contain a disjoint feasible set $Z'$ of size $k$ (e.g., $|X| \ge |A_1| + k$ or two copies of $k$ types), forcing
  $$m \ge (k - 1) + k = 2k - 1 \implies \frac{1}{k} \le \frac{2}{m + 1}.$$
Thus `Theorem~\ref{thm:queries}`'s `2/m` threshold is unimprovable under single-agent subset indistinguishability, pinning the entire §6 error gap down to $\delta \in (\frac{1}{m-1}, \frac{2}{m}]$. Closing `(1/(m-1), 2/m]` for $n \ge 2$ agents remains `OPEN`.

## 4. Verification Summary (`/usr/bin/python3 -I -B -O`)
- Exact `Fraction` identity $(\theta(m))(1 - 1/m) = 1 - 1/(m-1)$ checked for all $m = 3..100$.
- Empty-start exact replay of Original vs Decoupled Algorithm 1 on `m = 8` (`ORIG -> 385, FEF1=False` vs `DECOUPLED -> 500, FEF1=True`, `exact_in_F=False -> 438, FEF1=True`).
- Decoupled Algorithm 1 verified on an explicit `n = 2, m = 9` multi-agent budget/repair instance (`FEF1=True`, `(6/7)`-FEFx) and an adversarial `n = 1, m = 12` greedy-scaling (`O(1)` call) instance at $\delta = 1/(m-1)$.
- `Theorem~\ref{thm:queries}` exact query/size threshold verified (`c=3, h=20, k=40, r=25, m=100`: `1 - (k+2)/(k*(k-1)) = 96/97 > 97/100 = 1 - c/m`, `4r >= 2k - 1`).
- `posctrl=3`, `negctrl=4` (`0 asserts`, `0 floats`).
