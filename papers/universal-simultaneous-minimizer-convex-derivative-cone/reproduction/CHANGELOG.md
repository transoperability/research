# Changelog

## 1.0.1
- Enlarged the convex-derivative cone $\mathcal{G}_{\mathrm{inc}}$ (Abstract and Section 1) from $C^2([0,M])$ to $C^1([0,M]) \cap C^2((0,M])$ with $\int_0^M u\,|g''(u)|\,du < \infty$ following post-release review, so that $u^p$ for $1 < p < 2$ is rigorously contained in $\mathcal{G}_{\mathrm{dec}} := -\mathcal{G}_{\mathrm{inc}}$ (noting that $u^p \notin C^2([0,M])$ at $0$).
- Updated the integration-by-parts step in the proof of Theorem 2 to integrate on $[\varepsilon, x_+]$ and let $\varepsilon \to 0^+$ (using $\varepsilon h_+'(\varepsilon) \to 0$, $h_+(\varepsilon) \to 0$, and $u\,|g''(u)| \in L^1(0,M)$), and simplified the $h_+$ positivity argument.
- Removed the duplicated phrase `At $v = v_{\max}$` in Corollary 3 item 3.
