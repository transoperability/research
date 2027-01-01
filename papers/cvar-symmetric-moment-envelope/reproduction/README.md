# Symmetric bounded-support moment envelopes for conditional value-at-risk (`1.0.1`)

Companion extension to Concept DOI `10.5281/zenodo.24961794` (public release `1.0.0`: `doi:10.5281/zenodo.24961795`).

## Main Results
- **Lemma 1 (Symmetric CVaR reduction)**: Reduces $\mathrm{CVaR}_\beta(Y)$ for symmetric $Y = \frac{1}{2} + X \in [0,1]$ to $\mathrm{CVaR}_\alpha(Z)$ on $Z = |X| \in [0, 1/2]$ with $\mathbb{E}[Z^2] = \sigma^2$.
- **Theorem 2 (Four-regime symmetric upper envelope)**: Splits $(0,1)$ at $2\sigma^2 \le 1/2 \le 1-2\sigma^2$ into four exact regimes, attained by explicit three- and four-point symmetric laws (and the Bernoulli law on $\{0,1\}$ at $\beta = 1/2$).
- **Theorem 3 (Three-regime symmetric lower envelope)**: Splits $(0,1)$ at $\sigma \le 1-\sigma$ into three exact regimes, attained by $\{1/2-\sigma, 1/2+\sigma\}$ and $\{0, 1/2, 1\}$.
- **Corollary 4 (Bernoulli collapse & asymmetric comparison)**: All five thresholds coalesce at $1/2$ when $\sigma^2 = 1/4$, while for $\sigma < 1/2$ symmetry strictly tightens the upper envelope and strictly lifts the lower envelope on $(1/2,1)$.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/verify_release.py
```
Expected output:
```text
RELEASE_REPLAY_PASS sym_upper=7 sym_lower=7 pos_ctrl=10 neg_ctrl=3
```

Concept DOI: `10.5281/zenodo.25290556`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25857083
