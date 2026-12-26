# REPORT — One-Integer-Width Bracket $M_\beta$ for Spectral Radius with Matching Number (`arXiv:2612.01284v1`)

## 1. Origin & Primary Source
- `arXiv:2612.01284v1` (Dec 1, 2026), *Maximum adjacency spectral radius of graphs with given size and matching number* Theorem 1.1(iii)(b), Lemma 4.10, and equations (4.15)–(4.16).
- Authors proved $\frac{5\beta^2 - 3\beta}{2} + 2 \le M_\beta \le \frac{5\beta^2 - \beta}{2}$ (a width-$(\beta - 2)$ window) for all $\beta \ge 5$, and computed $M_5 = 59$.

## 2. Main Result (Universal $O(1)$-Width Collapse for All $\beta \ge 5$)
By polynomial reflection in $\mathbb{Q}(\sqrt{21})[t]$ ($t = \beta - 5 \ge 0$) at $x_{\mathrm{lo}} = 2\beta - \frac{6}{7} + \frac{1}{10\beta}$ and $x_{\mathrm{hi}} = 2\beta - \frac{6}{7} + \frac{1}{7\beta}$, we prove unconditionally for **every** $\beta \ge 5$:
$$\sqrt{\frac{3}{7}}\,\beta + \frac{1}{8} < \gamma_\beta < \sqrt{\frac{3}{7}}\,\beta + \frac{1}{6}.$$
Hence $M_\beta = \binom{\beta}{2} + \beta(2\beta - 1) + \lceil \gamma_\beta \rceil$ is narrowed from width $\beta - 2$ to **width at most $1$** (and gives the **exact single integer** on a set of natural density $23/24$, e.g. $M_5 = 59$, $M_6 = 86$, $M_7 = 117$).

## 3. Verification
Lean verifies the four polynomial comparisons. The paper gives the hand proof that transfers these signs to the cutoff, and the ceiling comparison gives the stated natural density.
- Lean 4.35.0 (`Init`-only, `-DwarningAsError=true`, `0 sorry`, `[propext, Quot.sound]`): `SpectralMatchingThreshold.lean`.
- Pure stdlib `Fraction` verifier (`env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O`, `0` floats, `0` asserts): `verify_spectral_matching_20261203.py`.
