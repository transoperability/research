---
title: Identifiability and Focusing in Nanocrystal Growth Models
author: Henry Chan Jung
keywords: ["nanocrystal growth", "population balance", "identifiability", "Gibbs-Thomson", "B2AGI", "Transoperability"]
---

```{=typst}
#align(center)[
  #text(size: 9.5pt)[B2AGI · TRANSOPERABILITY] \
  #text(size: 9.5pt)[ORCID #link("https://orcid.org/0009-0007-6512-3326")[0009-0007-6512-3326]] \
  #v(2pt)
  Version 1.0.1 · 9 December 2026 (first published 9 December 2026) \
  #text(size: 9pt)[_Research note_] \
  #text(size: 8.5pt)[Zenodo record and replay archive: #link("https://doi.org/10.5281/zenodo.24980676")[doi:10.5281/zenodo.24980676]]
]
```

## Abstract

Integrated population balances separate growth and detachment when two observation windows have distinct exposure ratios. We derive the exact drift threshold at which that separation fails, and a finite family of residual tests for fitting nonnegative rates across many windows. A two-crystal Gibbs–Thomson model admits simultaneous broadening of absolute width and narrowing of relative dispersion. A facet-growth example with a simple zero in its velocity approaches a finite thickness logarithmically in the remaining gap and reaches it only in infinite time.

## Context and contribution

Taeghwan Hyeon and co-workers showed that nanocrystals of one uniform size can come straight out of the reaction flask, with no size sorting afterwards. They first made monodisperse maghemite crystallites, tunable from 4 to 16 nm (Hyeon et al., 2001), and then up to 40 g of monodisperse nanocrystals in a single reaction by a route that works for many transition-metal oxides (Park et al., 2004), where monodisperse means a size variation below 5%. When no sorting is needed, nucleation and growth themselves have to produce the uniformity, and which stages of growth sharpen or broaden a size distribution became a question of mechanism.

Hyeon is among the authors of a recent study that watched such growth particle by particle. Liquid-phase TEM tracking of hundreds of growth trajectories has shown size-dependent multiphasic dynamics, including coalescence, that current theories do not explain, together with a chemical potential of small particles that deviates strongly from the Gibbs–Thomson equation (Kim et al., 2025). In-situ imaging of platinum nanocubes has shown all low-index facets growing at similar rates until the {100} facets stop (Liao et al., 2014).

This note asks what such records can identify. Section 1 gives the exact condition under which integrated population balances separate growth from detachment; when the exposure ratios of two observation windows differ by a factor of 1.2, a relative drift of 1/11 in the monomer exposure can already make the two window equations degenerate. Section 2 gives a finite set of residual tests for many windows, Section 3 a two-crystal model in which absolute and relative focusing disagree, and Section 4 the precise scope of a finite-thickness arrest. The authors have released per-particle size tracks for gold, platinum, CdSe and iron-oxide systems (Nanoparticle_Growth repository, commit 7a320ca); this note does not refit them.

## 1. Integrated flux and identifiability

Let $\rho_k(t)$ be the number density of size class $k\le N$, $J_k$ the net flux from class $k$ to $k+1$, $C_k$ the net coalescence source and $m(t)$ the free-monomer concentration. For the finite balance $\dot\rho_k=J_{k-1}-J_k+C_k$ put $S_n=\sum_{k>n}\rho_k$. Telescoping gives $J_n=\dot S_n+J_N-\sum_{k>n}C_k$. If $J_n=a_nm\rho_n-d_n\rho_{n+1}$, integration on $W$ gives
$$F_n=a_nP_n-d_nQ_n,\quad F_n=[S_n]_{\partial W}+\int_W(J_N-\textstyle\sum_{k>n}C_k),\quad P_n=\int_Wm\rho_n,\quad Q_n=\int_W\rho_{n+1}.$$
The end-flux and coalescence terms enter the observation model explicitly. In a closed system with $m(t)=M-M_c(t)$, where $M_c(t)$ is the monomer held in crystals, write $P_n=MA_n-B_n$ for $A_n=\int_W\rho_n$ and $B_n=\int_WM_c\rho_n$. For $a_n>0$, using $u_n=1/a_n$ and $v_n=d_n/a_n$ makes $u_nF_n+v_nQ_n-MA_n=-B_n$ affine in the unknowns. A constant common monomer rescaling with factor $s>0$ would require $M'=sM+(1-s)M_c(t)$. A nonconstant $M_c(t)$ excludes this particular rescaling ambiguity. Uniqueness still requires full rank in the window equations.

For two windows with positive $P_j,Q_j$ and determinant $D=P_1Q_2-P_2Q_1\ne0$, independent errors $|\eta_j|\le\varepsilon$ yield the exact coordinate projections
$$|a-a_0|\le \varepsilon(Q_1+Q_2)/|D|,\qquad |d-d_0|\le\varepsilon(P_1+P_2)/|D|.$$
Cramer's rule proves both upper bounds and selecting the two error signs appropriately attains each. The two coordinate extrema need not occur together. In the unconstrained projected fit, the first error radius that reaches the $a=0$ axis is $|a_0D|/(Q_1+Q_2)$, with an analogous formula for $d$. Under monomer drift $P_j\mapsto P_j(1+\delta_j)$ with $|\delta_j|\le\delta$, the perturbed determinant first reaches zero at $\delta=|D|/(P_1Q_2+P_2Q_1)$. This follows from the linear determinant perturbation and its attainable opposite-sign corners. A 1.2 exposure ratio therefore gives $1/11$.

## 2. Simultaneous residual tests

For $n$ windows ordered by strictly increasing $P_i/Q_i$, let $D_{ij}=P_jQ_i-P_iQ_j>0$ for $i<j$. Positive $P_i,Q_i$ are assumed. Define one strip per window by $|aP_i-dQ_i-\widetilde F_i|\le\varepsilon$. All strips and $a,d\ge0$ intersect if and only if $\varepsilon$ dominates zero and the following quantities:
$$
\frac{|D_{jk}\widetilde F_i-D_{ik}\widetilde F_j+D_{ij}\widetilde F_k|}{D_{jk}+D_{ik}+D_{ij}}\quad (i<j<k),
$$
$$
\frac{Q_j\widetilde F_i-Q_i\widetilde F_j}{Q_i+Q_j},\qquad
\frac{P_j\widetilde F_i-P_i\widetilde F_j}{P_i+P_j}\quad(i<j).
$$
For three strips the single linear dependence of their normals gives the first test by projecting the error box onto that dependence. For two strips and one nonnegativity half-plane, solving the two-window equations gives the corresponding second or third test. One strip meets the nonnegative quadrant since $P_i,Q_i>0$. Two strips alone meet since their normals are independent. These are all families of at most three sets, so Helly's theorem in $\mathbb R^2$ yields the equivalence. Multiplying all $P_i$ by the same positive constant rescales the determinants in the first ratio and leaves it invariant.

## 3. Two notions of focusing

For two growing crystals $r^*<r_1<r_2$ with $\dot r=C(r-r^*)/r^2$ at common $C>0$, the sign of $\dot r_2-\dot r_1$ is the sign of $r^*(r_1+r_2)-r_1r_2$. The sign of $d\log(r_2/r_1)/dt$ is the sign of $r^*(r_1^2+r_1r_2+r_2^2)-r_1r_2(r_1+r_2)$. These follow by using common positive denominators and factoring $r_2-r_1$. The absolute-width and relative-dispersion cutoffs are thus
$$r_{\mathrm{abs}}=\frac{r_1r_2}{r_1+r_2},\qquad r_{\mathrm{rel}}=\frac{r_1r_2(r_1+r_2)}{r_1^2+r_1r_2+r_2^2}.$$
The second is larger because $(r_1+r_2)^2>r_1^2+r_1r_2+r_2^2$. Hence when $r_{\mathrm{abs}}<r^*<r_{\mathrm{rel}}$ the absolute width increases while $r_2/r_1$ decreases. This window lies inside the growth regime $r^*<r_1$: indeed $r_{\mathrm{rel}}<r_1$ is equivalent to $r_1r_2+r_2^2<r_1^2+r_1r_2+r_2^2$, which always holds. For example, $r_1=2$, $r_2=3$ give $r_{\mathrm{abs}}=6/5$ and $r_{\mathrm{rel}}=30/19$, so every $r^*\in(6/5,30/19)$ broadens the absolute gap while narrowing the ratio. The coefficient of variation of an equally weighted two-point population is $(r_2-r_1)/(r_2+r_1)$, strictly increasing in $r_2/r_1$. The conclusion applies directly to that two-point model. A many-crystal distribution needs a separate moment calculation. The rate law is of Gibbs–Thomson form; since Kim et al. (2025) report strong deviations from that form for small particles, the focusing window applies in the size range where the form holds.

## 4. Facet geometry and finite-time limits

In a cube of axial half-thickness $h_{100}$, the support distances along normalized face-diagonal and body-diagonal directions are $\sqrt2\,h_{100}$ and $\sqrt3\,h_{100}$. These are the redundancy thresholds of the corresponding plane families relative to the cube. With $h_{100}$ fixed and competing planes starting at the same axial half-thickness, their individual redundancy times are $(\sqrt2-1)h_{100}/v_{110}$ and $(\sqrt3-1)h_{100}/v_{111}$ at constant positive speeds. Their order is decided by $v_{110}/v_{111}>(\sqrt2-1)/(\sqrt3-1)$ (approximately 0.565826).

For a separately specified moving axial face, $\dot h=v_0(1-(h/h_*)^2)$ with $0\le h<h_*$ and $h(0)=0$ gives
$$t(u)=\frac{h_*}{2v_0}\log\!\frac{1+u}{1-u},\qquad u=h/h_*.$$
It follows by integrating $(1-u^2)^{-1}$. The supremum $h_*$ is approached but never reached at finite time. The modeled times for $u=0.9,0.99,0.999$ exceed 1.47, 2.64 and 3.79 in units of $h_*/v_0$. The speed ratio is at least 0.99 on $h\le0.1h_*$. More generally the time is finite if $\int^{h_*}dh/v(h)$ converges. For instance $v(h)=v_0\sqrt{1-h/h_*}$ on $h\le h_*$ is continuous at the terminal thickness and reaches it at $2h_*/v_0$. This counterexample sets the scope of the logarithmic result.

## 5. Evidence

Published growth studies motivate the observation and facet models (Kim et al., 2025; Liao et al., 2014). The companion replays numerical summaries taken from the authors' released tracking tables (Nanoparticle_Growth repository, commit 7a320ca). Those tables were not refitted here, and supplementary tables S5/S17 of the original article were not consulted, so source-level claims beyond the stated models are not made. The numerical thresholds above concern the stated models.

## Acknowledgements

We thank Ji-Hyun Kim and co-authors of Kim et al. (2025), among them Taeghwan Hyeon, Jaeyoung Sung and Jungwon Park, for releasing their nanoparticle growth trajectories and figure code, and Jingyu Kang for the public repository from which the companion's tabular snapshots were taken. We thank Taeghwan Hyeon and co-workers for the syntheses of monodisperse nanocrystals without size sorting that frame the focusing question of Section 3.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## References

- Hyeon, T., Lee, S. S., Park, J., Chung, Y. and Na, H. B. (2001). Synthesis of highly crystalline and monodisperse maghemite nanocrystallites without a size-selection process. *Journal of the American Chemical Society* 123, 12798–12801. [doi:10.1021/ja016812s](https://doi.org/10.1021/ja016812s)
- Kim, J.-H., Kim, J., Kim, B. H., Song, S., Kang, J., Rhee, J. et al. (2025). Multiphasic size-dependent growth dynamics of nanoparticle ensembles. *Proceedings of the National Academy of Sciences* 122, e2424950122. [doi:10.1073/pnas.2424950122](https://doi.org/10.1073/pnas.2424950122)
- Liao, H.-G., Zherebetskyy, D., Xin, H., Czarnik, C., Ercius, P., Elmlund, H. et al. (2014). Facet development during platinum nanocube growth. *Science* 345, 916–919. [doi:10.1126/science.1253149](https://doi.org/10.1126/science.1253149)
- Nanoparticle_Growth repository (J. Kang), commit 7a320ca (2025). Per-particle growth trajectories for gold, platinum, CdSe and iron-oxide systems and figure code for Kim et al. (2025). [github.com/JGKang92/Nanoparticle_Growth](https://github.com/JGKang92/Nanoparticle_Growth/tree/7a320cae71a1f923d9bf7ff92ab631f26d37b6d1)
- Park, J., An, K., Hwang, Y., Park, J.-G., Noh, H.-J., Kim, J.-Y. et al. (2004). Ultra-large-scale syntheses of monodisperse nanocrystals. *Nature Materials* 3, 891–895. [doi:10.1038/nmat1251](https://doi.org/10.1038/nmat1251)
