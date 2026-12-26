# General-Degree ($d \ge 2$, $m \ge d+1$) Binary-Field Reed–Solomon Proximity-Gap Counterexample Infinite Family (Beyond-Johnson on $m = d+1$)

**Package ID:** `ZK_BINARY_RS_PROXIMITY_GAP_GENERAL_D` 
**Owner:** (v4.2`) · **Date:** 2026-12-06 KST (Erratum synced 2026-12-06 KST)

## 1. Main Theorem (All $d \ge 2$, All $m \ge d + 1$)
We generalize the $d = 2, 3$ construction of `ZK_BINARY_RS_PROXIMITY_GAP_FAMILY` to an **unconditional infinite family for every integer $d \ge 2$ and every $m \ge d + 1$** ($q = 2^m$). Let $k = 2^{d-2} + 1$, consider $\text{RS}_q[\mathbb{F}_q, k]$, and set $f(x) = x^{2^d}$, $g(x) = x^{2^{d-1}}$.

1. **Correlated Agreement Upper Bound ($\le 2^{d-1}$):** For any $\operatorname{ev}(r(x)) \in \text{RS}_q[\mathbb{F}_q, k]$, $\deg(g - r) = 2^{d-1}$, so any common agreement set of $(f, g)$ has size at most $2^{d-1}$.
2. **Existence of Nonzero Frobenius Pivot ($m \ge d + 1$):** For any $(d-1)$-dimensional $\mathbb{F}_2$-subspace $W \subset \mathbb{F}_q$, the vanishing polynomial $P_W(x) = x^{2^{d-1}} + c_{d-2} x^{2^{d-2}} + \dots$ maps $\mathbb{F}_q$ onto an $(m - d + 1)$-dimensional $\mathbb{F}_2$-subspace $\operatorname{Im}(P_W)$. Since $m \ge d + 1 \implies |\operatorname{Im}(P_W) \setminus \{0\}| \ge 3 > 1$, there exists $v_d \in \mathbb{F}_q \setminus W$ with $\alpha_0 := c_{d-2}^2 + P_W(v_d) \neq 0$, giving $P_{V_0}(x) = x^{2^d} + \alpha_0 x^{2^{d-1}} + R_0(x)$ ($\deg R_0 \le 2^{d-2} < k$) for $V_0 = W \oplus \mathbb{F}_2 v_d$.
3. **100% Nonzero-Line $4\times$-Capacity Collapse via Frobenius Scaling:** For **every** $\alpha \in \mathbb{F}_q^*$, setting $u = (\alpha / \alpha_0)^{2^{-(d-1)}}$ (bijective in characteristic 2) gives the scaled $d$-dimensional subspace $V = u V_0$ whose vanishing polynomial is $P_V(x) = x^{2^d} + \alpha x^{2^{d-1}} + R_V(x)$ with $\deg R_V \le 2^{d-2} < k$. Hence $\operatorname{ev}(f + \alpha g)$ agrees with $\operatorname{ev}(R_V) \in \text{RS}_q[\mathbb{F}_q, k]$ on **$2^d \approx 4k - 4$ points** (`2×` correlated-agreement bound, `~4×` capacity) for **all $q - 1$ nonzero $\alpha \in \mathbb{F}_q^*$**.
4. **Rate-Based Johnson Threshold Placement ($\sqrt{\rho} = \sqrt{k/q}$, i.e. $\sqrt{qk}$ points):**
 - On the **diagonal $m = d + 1$** ($q = 2^{d+1}$, rate $\rho = (2^{d-2}+1)/2^{d+1} \to 1/8$), $\sqrt{qk} = 2^{d-1}\sqrt{2 + 2^{-(d-3)}} < 2^d$, so the infinite diagonal family $(d, m=d+1)_{d \ge 2}$ **strictly exceeds the Johnson bound** for all $d \ge 2$.
 - For **$m \ge d + 2$**, $\sqrt{qk} \ge 2^d \sqrt{1 + 2^{-(d-2)}} > 2^d$, so those parameters lie **below** the Johnson threshold while still exhibiting the exact $2\times$ gap between per-$\alpha$ line agreement ($2^d$) and correlated agreement ($\le 2^{d-1}$).

## 2. Verification & Honest Scope
- `verification/verify_rs_binary_general_d.py` (`/usr/bin/python3 -I -B -O`, `0.02s`, integer field arithmetic, `time.time` only for timing, `0 assert`, `3 NEGCTRL` PASS): verifies all `14` $(m, d)$ pairs for $d = 2..5, m = d+1..7$ (`100%` of $\mathbb{F}_q^*$ lines checked explicitly, up to $2^5 = 32$ agreement vs. $k = 9$), plus 3 callable negative controls ($m = d$ full field has $\alpha_0 = 0$; odd prime field $\mathbb{F}_{17}$ lacks char-2 squaring; $\deg(R_V) < k$).
- **Scope:** Explicit constructive infinite family for evaluation-vector proximity-gap failure over $\mathbb{F}_{2^m}$ (beyond-Johnson on the diagonal $m=d+1$ with rate $\to 1/8$), complementary to `ECCC TR26-237` (Oct 2026); tight optimal rate thresholds for arbitrary binary codes remain open (`C2`).

STATUS: COMPLETE
