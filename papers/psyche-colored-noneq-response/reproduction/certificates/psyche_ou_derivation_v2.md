# Exact Closed-Form Colored-Noise Multipliers for Weighted-Laplacian Nonequilibrium Response Operators (v2)

**Target:** `arXiv:2611.32130v1` (D. Wu, Y. Wang, R. Wang, Y. Wu, Discussion extension to temporally correlated driving).

Let $\dot{\mathbf{x}} = -\mathbf{A}\mathbf{x} + \bm{\eta}(t)$ on a reciprocal symmetric network $\mathbf{A} = \mathbf{Q}\operatorname{diag}(\lambda_1,\dots,\lambda_N)\mathbf{Q}^\top \succ 0$, driven by Ornstein–Uhlenbeck colored Gaussian noise
$$\dot{\bm{\eta}} = -\frac{1}{\tau_c}\bm{\eta} + \frac{\sqrt{2\mathbf{D}}}{\tau_c}\bm{\xi}(t), \qquad \langle \bm{\eta}(t_1)\bm{\eta}^\top(t_2) \rangle = \frac{\mathbf{D}}{\tau_c} e^{-|t_1 - t_2|/\tau_c},$$
whose total integrated noise strength $\int_{-\infty}^\infty \langle \bm{\eta}(t)\bm{\eta}^\top(0)\rangle\,dt = 2\mathbf{D}$ matches the white-noise normalization of `arXiv:2611.32130v1` as $\tau_c \to 0^+$.

## Exact Mode-Pair Lyapunov Solution
In the eigenbasis $\hat{\mathbf{D}} = \mathbf{Q}^\top \mathbf{D}\mathbf{Q}$, the $2\times 2$ augmented Lyapunov equation $\mathbf{M}\bm{\Sigma} + \bm{\Sigma}\mathbf{M}^\top = -2\gamma^2 \hat{\mathbf{D}}_{\mathrm{ext}}$ ($\gamma = 1/\tau_c$) decouples cleanly per eigenmode pair $(\lambda_i, \lambda_j)$:
$$S_{x_i x_j} = \hat{D}_{ij}\,\frac{\lambda_i\tau_c + \lambda_j\tau_c + 2}{(\lambda_i + \lambda_j)(1 + \lambda_i\tau_c)(1 + \lambda_j\tau_c)}, \qquad S_{\eta_i x_j} = \frac{\hat{D}_{ij}}{1 + \lambda_j\tau_c}.$$
Hence the lagged time-reversal asymmetry $\Lambda_{ij}(t) = C_{x,ij}(t) - C_{x,ji}(t)$ decomposes into exactly three exponential modes $e^{-\lambda_i t}, e^{-\lambda_j t}, e^{-t/\tau_c}$ (with white-noise baselines $J_0 = \frac{2(\lambda_i-\lambda_j)^2}{\lambda_i\lambda_j(\lambda_i+\lambda_j)^3}$ and $\Omega_0 = \frac{2(\lambda_i-\lambda_j)^2 K}{\lambda_i^2\lambda_j^2(\lambda_i+\lambda_j)^4}$, where $K := \lambda_i^2 + 4\lambda_i\lambda_j + \lambda_j^2$):

1. **Initial Probability Flux / EPR Multiplier:**
   $$R_{\mathrm{flux}}(\lambda_i, \lambda_j; \tau_c) := \frac{\dot{\Lambda}_{ij}(0;\tau_c)}{\dot{\Lambda}_{ij}(0;0)} = \frac{1}{(1 + \lambda_i\tau_c)(1 + \lambda_j\tau_c)}.$$
2. **Time-Integrated $L^2$ Asymmetry Multiplier ($w(t)=1$):**
   $$R_{\mathrm{J}}(\lambda_i, \lambda_j; \tau_c) := \frac{\int_0^\infty \Lambda_{ij}(t;\tau_c)^2\,dt}{\int_0^\infty \Lambda_{ij}(t;0)^2\,dt} = \frac{(\lambda_i + \lambda_j)^3\tau_c^3 + (3\lambda_i^2 + 7\lambda_i\lambda_j + 3\lambda_j^2)\tau_c^2 + 3(\lambda_i + \lambda_j)\tau_c + 1}{(1+\lambda_i\tau_c)^3 (1+\lambda_j\tau_c)^3}.$$
3. **Lag-Weighted Response Multiplier ($w(t)=2t$):** Defining $K := \lambda_i^2 + 4\lambda_i\lambda_j + \lambda_j^2$,
   $$R_{\Omega}(\lambda_i, \lambda_j; \tau_c) := \frac{\int_0^\infty 2t\,\Lambda_{ij}(t;\tau_c)^2\,dt}{\int_0^\infty 2t\,\Lambda_{ij}(t;0)^2\,dt} = \frac{N_6(\lambda_i, \lambda_j; \tau_c)}{(1+\lambda_i\tau_c)^4(1+\lambda_j\tau_c)^4 K},$$
   where the degree-6 numerator is explicitly
   $$\begin{aligned}
   N_6(\lambda_i,\lambda_j;\tau_c) &= K + 4K(\lambda_i+\lambda_j)\tau_c + 2\bigl(3\lambda_i^4 + 20\lambda_i^3\lambda_j + 36\lambda_i^2\lambda_j^2 + 20\lambda_i\lambda_j^3 + 3\lambda_j^4\bigr)\tau_c^2 \\
   &\quad + 4(\lambda_i+\lambda_j)\bigl(\lambda_i^4 + 9\lambda_i^3\lambda_j + 18\lambda_i^2\lambda_j^2 + 9\lambda_i\lambda_j^3 + \lambda_j^4\bigr)\tau_c^3 \\
   &\quad + \bigl(\lambda_i^6 + 20\lambda_i^5\lambda_j + 72\lambda_i^4\lambda_j^2 + 108\lambda_i^3\lambda_j^3 + 72\lambda_i^2\lambda_j^4 + 20\lambda_i\lambda_j^5 + \lambda_j^6\bigr)\tau_c^4 \\
   &\quad + 4\lambda_i\lambda_j(\lambda_i+\lambda_j)^5\tau_c^5 + \lambda_i^2\lambda_j^2(\lambda_i+\lambda_j)^4\tau_c^6,
   \end{aligned}$$
   which manifestly satisfies $R_\Omega(\lambda_i,\lambda_j;0) = 1$ and matches the full symbolic SymPy check in `verification/verify_psyche_colored_ou_v2.py`.
