# Addendum: Complete Elimination of Empty Spoke–Rim Wheels in $\mathcal{C}^*$ and $\mathcal{D}^*_{28}$

**Bundle:** `PSYCHE_L24_CONJ11_DISPROOF`  


---

## Theorem (No Wheels Without $\mathrm{P(iii)}^\circ$ in $\mathcal{C}^*$ or $\mathcal{D}^*_{28}$)

Let $\mathcal{C}^* = \mathcal{C}_{24} \cup \{35\}$ ($n=6$) and $\mathcal{D}^*_{28} = \{c \cup \{7\} : c \in \mathcal{C}^*\} \cup \{\varnothing\}$ ($n=7$). Suppose a quadruple $\mathcal{W} = (\sigma_1, \sigma_2, \sigma_3, \tau) \in (2^{[n]})^4$ satisfies conditions $\mathrm{W(i)}$ and $\mathrm{W(ii)}$ of Definition 2.14 (`arXiv:2510.20323v1`) / Definition 3.1 (`arXiv:2108.04995v2`) in every realization, i.e., combinatorial trunk conditions $\mathrm{P(i)}$ and $\mathrm{P(ii)}$. If $\mathcal{W}$ violates $\mathrm{P(iii)}^\circ$ — that is, $\sigma_j \cup \tau \notin \Delta$ for at least one $j \in \{1, 2, 3\}$ — then there exists an explicit open realization $\mathcal{U}^{(\tau)}$ of the code on $\mathbb{R}$ in which:
1. $U_\tau$ and $U_{\sigma_1} \cap U_\tau, U_{\sigma_2} \cap U_\tau, U_{\sigma_3} \cap U_\tau$ are all **convex** (each is either a single open interval $(a, b)$ or $\varnothing$), AND
2. Because $\sigma_j \cup \tau \notin \Delta$ forces $U_{\sigma_j} \cap U_\tau = \varnothing$ in $\mathcal{U}^{(\tau)}$, **no line segment** has endpoints in $U_{\sigma_1}\cap U_\tau$ and $U_{\sigma_3}\cap U_\tau$ while meeting $U_{\sigma_2}\cap U_\tau$.

Hence $\mathrm{W(iii)}$ fails in $\mathcal{U}^{(\tau)}$, so $\mathcal{W}$ is **not a wheel** of $\mathcal{C}^*$ or $\mathcal{D}^*_{28}$. Combined with the exhaustive Lean 4 + Python checks of $\mathrm{P(i)}+\mathrm{P(ii)}+\mathrm{P(iii)}^\circ$, neither $\mathcal{C}^*$ across all $64^4$ tuples nor $\mathcal{D}^*_{28}$ across all $128^4$ tuples possesses **any** realization-wheel at all (`W(i)+W(ii)+W(iii)`).

### Proof by Case Analysis

1. **Case $\tau = \varnothing$:** Condition $\mathrm{P(i)}$ gives $\sigma_1 \cup \sigma_2 \cup \sigma_3 \in \Delta$, contradicting $\mathrm{P(ii)}$ ($\sigma_1 \cup \sigma_2 \cup \sigma_3 \cup \varnothing \notin \Delta$).
2. **Case $\tau \notin \Delta$:** In every realization $\mathcal{U}$, $U_\tau = \varnothing$ and $U_{\sigma_j} \cap U_\tau = \varnothing$ ($j=1,2,3$), all of which are convex; yet no segment has an endpoint in $\varnothing$, so $\mathrm{W(iii)}$ fails in every realization.
3. **Case $\tau = \{7\}$ in $\mathcal{D}^*_{28}$:** Since $7$ belongs to every nonempty codeword of $\mathcal{D}^*_{28}$, $S \in \Delta(\mathcal{D}^*_{28}) \implies S \cup \{7\} \in \Delta(\mathcal{D}^*_{28})$, so $\mathrm{P(i)}$ and $\mathrm{P(ii)}$ cannot both hold.
4. **Case $\tau \in \Delta$ with $\tau \cap [6] \neq \varnothing$:** Every nonempty trunk $\operatorname{Tk}_{\mathcal{C}^*}(\tau \cap [6])$ equals one of the `11` canonical trunks below, each realized by open subintervals inside $(0, M)$:
   - $\tau \sim 1$: $U_1=(0,5), U_2=(0,3), U_3=(0,1), U_4=(2,5), U_5=(4,5), U_6=(2,3)$.
   - $\tau \sim 3$: $U_3=(0,5), U_1=U_2=(0,1), U_5=(2,5), U_6=(3,5), U_4=\varnothing$.
   - $\tau \sim 5$: $U_5=(0,5), U_1=U_4=(0,1), U_3=(2,5), U_6=(3,5), U_2=\varnothing$.
   - $\tau \sim 2$: $U_1=U_2=(0,3), U_3=(0,1), U_4=U_6=(2,3), U_5=\varnothing$.
   - $\tau \sim 4$: $U_1=U_4=(0,3), U_5=(0,1), U_2=U_6=(2,3), U_3=\varnothing$.
   - $\tau \sim 6$: $U_6=(0,3), U_1=U_2=U_4=(0,1), U_3=U_5=(2,3)$.
   - $\tau \sim 35$: $U_3=U_5=(0,3), U_6=(2,3), U_1=U_2=U_4=\varnothing$.
   - $\tau \sim 123, 1246, 145, 356$: $(0,1)$ on neurons of the facet, $\varnothing$ elsewhere.
   - For $\mathcal{D}^*_{28}$, set $U_7 = (0, M)$ on $(0, M)$.
   For each remaining nonempty codeword $c \notin \operatorname{Tk}(\tau)$, add a disjoint open interval $(10+2k, 11+2k)$ to $U_i$ iff $i \in c$. Because $\tau \not\subseteq c$, at least one $i \in \tau$ omits $(10+2k, 11+2k)$, preserving $U_\tau = (0, M)$. Every $U_{\sigma_j} \cap U_\tau$ is a finite intersection of open subintervals inside $(0, M)$, hence either $\varnothing$ or a single open interval — always convex.
   Verified exhaustively across all `27` nonempty faces of $\mathcal{C}^*$ and `55` nonempty faces of $\mathcal{D}^*_{28}$ by `python3 -I -B -O verification/verify_empty_spokerim.py`.
