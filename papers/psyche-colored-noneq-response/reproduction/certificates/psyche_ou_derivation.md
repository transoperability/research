# Exact Closed-Form Colored-Noise Multipliers for Weighted-Laplacian Nonequilibrium Response Operators

**Target:** `arXiv:2611.32130v1` (D. Wu, Y. Wang, R. Wang, Y. Wu, Discussion extension to temporally correlated driving).

Let $\dot{\mathbf{x}} = -\mathbf{A}\mathbf{x} + \bm{\eta}(t)$ on a reciprocal symmetric network $\mathbf{A} = \mathbf{Q}\operatorname{diag}(\lambda_1,\dots,\lambda_N)\mathbf{Q}^\top \succ 0$, driven by Ornstein–Uhlenbeck colored Gaussian noise
$$\dot{\bm{\eta}} = -\frac{1}{\tau_c}\bm{\eta} + \frac{\sqrt{2\mathbf{D}}}{\tau_c}\bm{\xi}(t), \qquad \langle \bm{\eta}(t_1)\bm{\eta}^\top(t_2) \rangle = \frac{\mathbf{D}}{\tau_c} e^{-|t_1 - t_2|/\tau_c},$$
whose total integrated noise strength $\int_{-\infty}^\infty \langle \bm{\eta}(t)\bm{\eta}^\top(0)\rangle\,dt = 2\mathbf{D}$ matches the white-noise normalization of `arXiv:2611.32130v1` as $\tau_c \to 0^+$.

## Exact Mode-Pair Lyapunov Solution
In the eigenbasis $\hat{\mathbf{D}} = \mathbf{Q}^\top \mathbf{D}\mathbf{Q}$, the $2\times 2$ augmented Lyapunov equation $\mathbf{M}\bm{\Sigma} + \bm{\Sigma}\mathbf{M}^\top = -2\gamma^2 \hat{\mathbf{D}}_{\mathrm{ext}}$ ($\gamma = 1/\tau_c$) decouples cleanly per eigenmode pair $(\lambda_i, \lambda_j)$:
$$S_{x_i x_j} = \hat{D}_{ij}\,\frac{\lambda_i\tau_c + \lambda_j\tau_c + 2}{(\lambda_i + \lambda_j)(1 + \lambda_i\tau_c)(1 + \lambda_j\tau_c)}, \qquad S_{\eta_i x_j} = \frac{\hat{D}_{ij}}{1 + \lambda_j\tau_c}.$$
Hence the lagged time-reversal asymmetry $\Lambda_{ij}(t) = C_{x,ij}(t) - C_{x,ji}(t)$ decomposes into exactly three exponential modes $e^{-\lambda_i t}, e^{-\lambda_j t}, e^{-t/\tau_c}$:
1. **Initial Probability Flux / EPR Multiplier:**
   $$R_{\mathrm{flux}}(\lambda_i, \lambda_j; \tau_c) := \frac{\dot{\Lambda}_{ij}(0;\tau_c)}{\dot{\Lambda}_{ij}(0;0)} = \frac{1}{(1 + \lambda_i\tau_c)(1 + \lambda_j\tau_c)}.$$
2. **Time-Integrated $L^2$ Asymmetry Multiplier ($w(t)=1$):**
   $$R_{\mathrm{J}}(\lambda_i, \lambda_j; \tau_c) := \frac{\int_0^\infty \Lambda_{ij}(t;\tau_c)^2\,dt}{\int_0^\infty \Lambda_{ij}(t;0)^2\,dt} = \frac{(\lambda_i + \lambda_j)^3\tau_c^3 + 3(\lambda_i^2 + \frac{7}{3}\lambda_i\lambda_j + \lambda_j^2)\tau_c^2 + 3(\lambda_i + \lambda_j)\tau_c + 1}{(1+\lambda_i\tau_c)^3 (1+\lambda_j\tau_c)^3}.$$
3. **Lag-Weighted Response Multiplier ($w(t)=2t$):** Rational ratio of degree-4 denominator $(1+\lambda_i\tau_c)^4(1+\lambda_j\tau_c)^4(\lambda_i^2 + 4\lambda_i\lambda_j + \lambda_j^2)$, recovering $1$ at $\tau_c = 0$.

These closed-form spectral multipliers act directly on the mode decomposition of `arXiv:2611.32130v1`, demonstrating strict monotone contraction of the nonequilibrium operating range as $\tau_c$ grows and stronger suppression of high-frequency eigenmode pairs $(\lambda_i, \lambda_j)$.
