---
title: Lifetime Bounds for Perovskite Solar Cells from Incomplete Degradation Data
author: Henry Chan Jung
keywords: ["perovskite photovoltaics", "lifetime prediction", "maximum power point tracking", "identifiability", "B2AGI", "Transoperability"]
---

```{=typst}
#align(center)[
  #text(size: 9.5pt)[B2AGI · TRANSOPERABILITY] \
  #text(size: 9.5pt)[ORCID #link("https://orcid.org/0009-0007-6512-3326")[0009-0007-6512-3326]] \
  #v(2pt)
  Version 1.0.1 · 9 December 2026 (first published 9 December 2026) \
  #text(size: 9pt)[_Research note_] \
  #text(size: 8.5pt)[Zenodo record and replay archive: #link("https://doi.org/10.5281/zenodo.24980716")[doi:10.5281/zenodo.24980716]]
]
```

## Abstract

A finite maximum-power-point tracking experiment can bound time to a performance threshold if the assumed degradation regime persists. We derive opposite sharp bounds for convex and concave cumulative loss from the same endpoint. Three equally spaced observations also yield a sharp moment bound on the nondecaying fraction of a completely monotone model. With bounded observation error, moment feasibility and the lifetime extrapolation are different questions. Two independent public archives illustrate model exclusions and failures of finite lifetime forecasts. On the common subset of 33 observed lifetimes, completely monotone intervals hit more often than two baselines but scored worse after interval width was penalized. In a right-censored holdout, 34 of 111 devices stayed above 80% beyond their finite upper forecast, so the convex-loss regime, combined with the error band used for those forecasts, fails for those devices.

## Context and contribution

In 2012 Hui-Seon Kim, Nam-Gyu Park and co-workers, with Michael Grätzel among the authors, replaced the liquid electrolyte of a lead iodide perovskite cell with the solid hole conductor spiro-MeOTAD (Kim et al., 2012). The cell converted 9.7% of standard sunlight into electricity, and the solid layer made it much more stable than the liquid-junction perovskite cells before it. That step opened the way to long ageing tests of perovskite cells, and the field's question has since widened from how efficient a cell is to how long it lasts. Park is also an author of the ISOS consensus statement on how such tests are run and reported, and of both stability records discussed below.

Long-duration stability tests of perovskite solar cells usually stop before the cell reaches 80% of its initial efficiency, the $T_{80}$ point of the ISOS reporting protocols (Khenkin et al., 2020). Recent records report 93.0% retention after 1,011 h at 85 °C under 1-sun illumination for a formamidinium lead iodide cell with a bismuth electrode (Miao et al., 2026) and 93% after 1,500 h at 85 °C under ISOS-L-2I for an inverted cell whose fullerene electron layer is kept from dimerising (Liang et al., 2025). Such endpoints are often converted to lifetimes by exponential extrapolation, and the conversion hides an assumption. For the inverted cell, the exponential through the endpoint reaches 80% near 4,600 h. That figure is an upper bound on the lifetime if the loss, measured on a logarithmic scale, accelerates, and a lower bound if it slows; the endpoint alone cannot tell which.

This note states exactly what a finite endpoint does and does not certify. Section 1 gives sharp bounds conditional on the degradation regime, Section 2 a sharp three-point test for a nondecaying fraction, and Section 3 a first-passage example with recovery. Section 4 confronts the regimes with two public ageing archives: in a right-censored holdout, 34 of 111 devices stayed above 80% beyond their finite upper forecast, so the convex-loss regime, together with the error band used for those forecasts, fails for those devices. The note does not analyse the original device traces of the cited records, which were unavailable.

## 1. Sharp extrapolation under a fixed regime

Normalize performance $R(0)=1$, with $R(t)>0$, set $H(t)=-\log R(t)$, and define $T_c=\inf\{t:R(t)\le c\}$ with $\inf\varnothing=\infty$. Suppose $R$ is continuous and nonincreasing, and $R(t_1)=y$ with $0<c<y<1$. The exponential through that point has crossing time
$$T_* = t_1\frac{\log(1/c)}{\log(1/y)}.$$
If $H$ is convex on the whole extrapolation horizon, then $T_c\le T_*$. If $H$ is concave on that horizon, then $T_c\ge T_*$. For $t\ge t_1$, convexity gives $H(t)\ge (t/t_1)H(t_1)$ by applying the convexity inequality to $t_1=(t_1/t)t+(1-t_1/t)0$. Concavity reverses it. The exponential gives equality in both classes. An upper bound requires the convexity assumption through $T_*$. Under unrestricted nonincreasing continuations, a constant continuation at $y$ gives $T_c=\infty$.

For an exponential mixture $R(t)=\int e^{-\lambda t}\,d\mu(\lambda)$, Cauchy–Schwarz gives $R(t+h)^2\le R(t)R(t+2h)$, hence $H$ is concave. Convex $H$ corresponds to a nondecreasing hazard when the derivative exists; we call this the increasing-failure-rate (IFR) class. A local convexity observation cannot establish such a regime after the last sample.

## 2. Three observations and the nondecaying fraction

Let $x=e^{-\lambda t_1}$ and allow $x=0$ in the compactified moment model. Write $a=\mathbb E[x]$, $b=\mathbb E[x^2]$, with $c<b\le a<1$ and $a^2\le b$. For integer $K\ge 2$, Hölder interpolation between the first and $K$th moments gives
$$\mathbb E[x^K]\ge b^{K-1}/a^{K-2}.$$
Equality is attained in the compactified model by mass $a^2/b$ at $b/a$ and the remaining mass at zero. An atom at zero corresponds to an idealized unlimited rate.

The maximum possible mass at $x=1$ is
$$p_*=\frac{b-a^2}{1-2a+b},\qquad r=\frac{a-b}{1-a}.$$
In fact $(x-r)^2/(1-r)^2$ majorizes the indicator of $\{1\}$. Its expectation equals $p_*$. The measure on $\{r,1\}$ with mean $a$ has second moment $b$ and attains the bound. Thus $p_*<c$ is equivalent to $a>c+\sqrt{(1-c)(b-c)}$. This strict test is exactly the condition for a finite uniform upper bound in the compactified model. When $p_*<c$, compactness of the moment family and continuity of $x^K$ give a uniform finite $K$: the open sets of measures with $\mathbb E[x^K]<c$ are increasing and cover the family by dominated convergence. When $p_*\ge c$, the extremal measure has no finite crossing. At equality $p_*=c$, one has $b>c$, so its second atom satisfies $0<r<1$ and keeps the curve strictly above $c$ at every finite time. At $b=0.93$ and $c=0.80$, the critical $a$ is between 0.961245 and 0.961246.

With symmetric absolute error $h$ on the two observed retained fractions, the most favorable corner for the log-convexity inequality is $(a-h,b+h)$. If the observed center already satisfies $b\ge a^2$, a corner $(a+h,b-h)$ reaches its boundary when $(a+h)^2=b-h$, namely when $h^2+(2a+1)h=b-a^2$. This is a curvature-sign threshold for the observation box where the relevant corners lie in the physical range. Full moment feasibility also requires $a^2\le b\le a$ for the chosen point.

## 3. First passage with recovery

For a nonempty compact family $\mathcal F$ of continuous candidate histories on $[0,B]$ under the uniform norm, define $J(t)=\min_{H\in\mathcal F}\max_{s\le t}H(s)$. Each history crosses $\theta$ by $t$ exactly when $J(t)\ge\theta$. The running maximum is 1-Lipschitz in the uniform norm, so the minimum is attained. Two piecewise-linear histories on knots $(0,1,2,3,4)$ with values $(0,2,0,0,0)$ and $(0,0,0,2,0)$ give a pointwise lower envelope of zero. Their full convex hull nevertheless has $J(4)=1$, since each convex combination has maximum $2\max(\lambda,1-\lambda)$.

## 4. Reported endpoints and archive comparisons

Liang et al. (2025) and Miao et al. (2026) concern different devices. Miao et al. report 93.0% retention after 1,011 h at 85 °C under 1-sun illumination with a bismuth electrode. The exponential interpolant puts the 80% crossing between 3,108.667 and 3,108.668 h. Liang et al. report 93% retention after 1,500 h at 85 °C under ISOS L-2I. Its corresponding interpolant puts the crossing between 4,612 and 4,613 h. Both crossing times describe interpolants of the reported endpoint, with bounds given by Section 1 under the assumed regime. The original device traces were unavailable for this analysis.

| Archive and condition | Curves examined | Curves meeting the condition |
|:--|--:|:--|
| Continuous illumination, nine-point grid, both log-curvature classes excluded at ±1 percentage point | 2,245 | 1,358 |
| Light/dark cycling, nine-point grid, both log-curvature classes excluded at ±1 percentage point | 144 | 42 |
| Light/dark cycling, completely monotone and IFR classes both excluded | 144 | 47 |
| Continuous-illumination holdout, right-censored tests with a finite IFR upper forecast | 111 | 34 stayed above 80% past the upper forecast |

For the 33 observed crossings with finite completely monotone intervals, the completely monotone, exponential and linear intervals covered 17, 13 and 14 cases respectively. Their median widths were 15.33, 5.18 and 4.63 h, and their mean Winkler scores at $\alpha=0.20$ were 92.16, 54.37 and 57.22 h (lower is better). This subset compares finite intervals on the same devices. The 9-point and 13-point grids and the censored and observed denominators are distinct. These tabulations are carried over from the archive analysis (continuous illumination: Hartono et al., 2023; light/dark cycling: Hartono et al., 2026) and are descriptive. The censored row has a sharper reading: by Section 1 the finite IFR forecast is an upper bound whenever the convex regime holds, so each of the 34 devices that outlived it is inconsistent with that regime together with the error band used to compute its forecast. The band belongs to the archive analysis and is not re-derived here.

## Reproducibility

Signed extrapolation bounds, the endpoint-atom certificate and the recovery example apply under their stated mathematical assumptions. No fitted acceleration parameter is interpreted as a measured device constant. The companion checks the core identities and numerical benchmarks.

## Acknowledgements

We thank Noor Titan Putri Hartono and co-authors for publishing the two maximum-power-point tracking ageing archives (Zenodo 8185883 and 21242242) on which Section 4 relies. We thank Nam-Gyu Park and co-authors for the 2012 solid-state perovskite cell that opened the way to long ageing tests of these devices, and Zheng Liang, Tianyin Miao and their co-authors for the retention endpoints used as the two worked cases in Section 4.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## References

- Hartono, N. T. P., Köbler, H., Graniero, P., Khenkin, M., Schlatmann, R., Ulbrich, C. et al. (2023). Perovskite solar cells ageing dataset, version 1.0. Zenodo dataset. [doi:10.5281/zenodo.8185883](https://doi.org/10.5281/zenodo.8185883)
- Hartono, N. T. P., Musiienko, A., Erdil, U., Morita, K., Gries, T. W., Liu, W. et al. (2026). Accelerated perovskite solar cells ageing dataset. Zenodo dataset. [doi:10.5281/zenodo.21242242](https://doi.org/10.5281/zenodo.21242242)
- Khenkin, M. V., Katz, E. A., Abate, A., Bardizza, G., Berry, J. J., Brabec, C. et al. (2020). Consensus statement for stability assessment and reporting for perovskite photovoltaics based on ISOS procedures. *Nature Energy* 5, 35–49. [doi:10.1038/s41560-019-0529-5](https://doi.org/10.1038/s41560-019-0529-5)
- Kim, H.-S., Lee, C.-R., Im, J.-H., Lee, K.-B., Moehl, T., Marchioro, A. et al. (2012). Lead iodide perovskite sensitized all-solid-state submicron thin film mesoscopic solar cell with efficiency exceeding 9%. *Scientific Reports* 2, 591. [doi:10.1038/srep00591](https://doi.org/10.1038/srep00591)
- Liang, Z., Xu, H., Huang, Z., Lei, X., Ye, J., Zhang, Y. et al. (2025). Suppression of PCBM dimer formation in inverted perovskite solar cells. *Nature Materials* 25, 267–274 (issue dated 2026). [doi:10.1038/s41563-025-02368-7](https://doi.org/10.1038/s41563-025-02368-7)
- Miao, T., Liu, S., Lei, X., Zhang, Y., Li, W., Zhou, Q. et al. (2026). An entropy-regulating molecular lock stabilizes formamidinium lead halide perovskite. *Science* 392, 742–748. [doi:10.1126/science.aeb9953](https://doi.org/10.1126/science.aeb9953)
