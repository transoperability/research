# Lower bounded-support moment envelopes and four-regime ambiguity spreads for conditional value-at-risk (`1.0.0`, `EXTERNAL RELEASE: HOLD`)

Companion extension to Concept DOI `10.5281/zenodo.24961794` (public release `1.0.0`: `doi:10.5281/zenodo.24961795`; private revision `1.0.1-rc1`).

## Main Results
- **Theorem 1 (Lower bounded-support moment-CVaR envelope)**: For any loss $Y \in [0,1]$ with mean $\mu \in (0,1)$ and variance $\sigma^2 \in (0,\mu(1-\mu)]$, $\underline{\mathrm{CVaR}}_\beta(\mu,\sigma^2)$ splits $(0,1)$ at $\beta_* = 1-\mu$ into two exact regimes: $\mu + \frac{\sigma^2}{1-\mu}\frac{\beta}{1-\beta}$ on $(0, 1-\mu]$ (attained by $Y_+^*$ on $\{c_{\min}, 1\}$) and $\mu + \sigma^2/\mu$ on $[1-\mu, 1)$ (attained by $Y_-^*$ on $\{0, c_{\max}\}$).
- **Corollary 2 (Four-regime ambiguity spread)**: Combining with $\overline{\mathrm{CVaR}}_\beta(\mu,\sigma^2)$ partitions $(0,1)$ at $0 < \beta_- \le 1-\mu \le \beta_+ < 1$ into four exact regimes for $\Delta_\beta = \overline{\mathrm{CVaR}}_\beta - \underline{\mathrm{CVaR}}_\beta$, collapsing identically to $0$ at the Bernoulli endpoint $\sigma^2 = \mu(1-\mu)$.
- **Corollary 3 (Unbounded-support contrast)**: Without $[0,1]$ support bounds, $\inf_{Y \in \mathcal{P}_{\mathbb{R}}(\mu,\sigma^2)} \mathrm{CVaR}_\beta(Y) = \mu$ (unattained) for all $\beta \in (0,1)$.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/verify_release.py
```
Expected output:
```text
RELEASE_REPLAY_PASS lower=10 spread=9 pos_ctrl=9 neg_ctrl=3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25290502
