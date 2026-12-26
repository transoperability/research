# Changelog

## 1.0.2 (23 December 2026)
Revisions addressing post-release review:
- Proof of Theorem 2 (Regime 2, $\mu\le x\le x_1$): handled the case $x\le (a_0+b_0)/2$ where the parabola vertex $t^*$ lies left of $\mu$, where $\Lambda_R$ is increasing on $[\mu,x]$ with $\Lambda_R(\mu)=\Lambda_L(\mu)\ge 0$.
- Proof of Theorem 2 ($x_2 < x < 1$): corrected the reversed derivative sign to $2\eta(1-b)-1=\frac{2(1-x)}{1-b}-1\le 0$ for $x\ge x_2=(1+b)/2$.
- Theorem 3 (first branch and proof): updated the first branch to $\min\{\mu/(1-\beta),\,\mu+d/(2(1-\beta))\}$ and added the $x\in[0,\mu)$ minimization argument for $d>\mu$ and $d\le\mu$.
- Remark 1: replaced the flawed $\min(\sigma, 2m\sigma^2/(m^2+\sigma^2))$ expression with the exact piecewise upper bound ($\sigma$ for $\sigma\le m$, $2m\sigma^2/(m^2+\sigma^2)$ for $\sigma>m$).
- Theorem 3 (comparison sentence): restricted strict improvement to the open interval $(\beta_1,\beta_2)$ and noted the Cantelli inequality holds automatically for $\beta>\beta_1$.
- Abstract: scoped the stated closed-form stop-loss envelope explicitly to $\sigma^2\ge d-\mu(1-\mu)$ and clarified the status of the left-clamped regime.
- Metadata and house sections: added explicit previous public version DOI, updated `CITATION.cff` (`type: article`, omitted release-date field, removed stale record DOI), standardized four-part Open Questions, verbatim Acknowledgments, and verbatim Use of AI tools disclosure.

## 1.0.1 (17 December 2026)
- Previous public version (`doi:10.5281/zenodo.25322475`).

## Version 1.0.3 (24 December 2026) — post-release review of v1.0.2
- Scoped verification statement in Section 4 to the exact witnesses in Table 1 and three negative controls (no full-domain claim from finite checks).
- Scoped Open Questions (Settled) explicitly to the Theorem 2(2) regime (sigma^2 >= d - mu(1-mu)); left-clamped regime noted open.
- Fixed Proof of Theorem 3 (case d <= mu) by splitting at sigma^2 <= d mu^2/(2 mu - d) vs. sigma^2 > d mu^2/(2 mu - d) to avoid negative atoms.
- Added external literature citations: Popoviciu (1935), Bhatia-Davis (2000), Scarf (1958), and Ben-Tal & Hochman (1972).
- Updated header to Version 1.0.3, both transoperability.com/.org URLs, and previous public version DOI 10.5281/zenodo.25552658.
