---
title: Bandwidth Overlap and Parameter Identifiability in Strained Strontium Ruthenate
author: Henry Chan Jung
keywords: ["strontium ruthenate", "flexoelectricity", "bandwidth", "identifiability", "B2AGI", "Transoperability"]
---

```{=typst}
#align(center)[
  #text(size: 9.5pt)[B2AGI · TRANSOPERABILITY] \
  #text(size: 9.5pt)[ORCID #link("https://orcid.org/0009-0007-6512-3326")[0009-0007-6512-3326]] \
  #v(2pt)
  Version 1.0.1 · 9 December 2026 (first published 9 December 2026) \
  #text(size: 9pt)[_Research note_] \
  #text(size: 8.5pt)[Zenodo record and replay archive: #link("https://doi.org/10.5281/zenodo.24980706")[doi:10.5281/zenodo.24980706]]
]
```

## Abstract

In an anchor-based bandwidth model for single-layer SrRuO3 heterostructures, the two anchor bandwidths labelled Sr and Ca lie 0.4 eV apart and cannot be distinguished by bandwidth alone when each carries a closed ±0.2 eV interval. We calculate the exact overlap and the angular sensitivity implied by a cosine-squared model. A separate local inverse problem shows why a quadratic Curie-temperature trend identifies only the sum of two contributions, and when an additional bandwidth measurement can separate them.

## Introduction

Bulk SrRuO3 is a ferromagnetic metal with a Curie temperature of around 160 K. Jeong Rae Kim, Tae Won Noh and co-authors took it to the limit of a single atomic layer, where its neighbours set its structure. They grew one SrRuO3 layer on BaTiO3, SrTiO3 or CaTiO3 (labelled 1Ba, 1Sr and 1Ca) and found, by photoemission and theory, three distinct correlated phases: a Fermi liquid, a Hund metal and a Mott insulator (Kim et al., 2023). The titanate decides how far the oxygen octahedra rotate, the rotation bends the Ru–O–Ru bonds and hinders hopping, and so the substrate tunes the bandwidth $W$ against a Coulomb energy $U$ that stays nearly fixed. Their dynamical mean-field calculations take $U=2.3$ eV and give $W=2.4$ eV for the Mott-insulating 1Ca layer and $W=2.8$ eV for 1Sr, which stays metallic but strongly correlated. In the same family of monolayers, Eun Kyo Ko, Noh and co-authors used symmetry-preserving interlayers to tune the orbital degeneracy of the Ru $t_{2g}$ levels and watched a metal–insulator transition open a different gap in different orbitals (Ko et al., 2023). Wei Peng, Daesu Lee and co-authors, with Noh, showed that a strain gradient, a flexoelectric field, pushes the Ru ions off centre in metallic SrRuO3 and changes its bands, with a possible enhancement of correlation and ferromagnetism (Peng et al., 2024a).

Comparisons across these studies often pass through one number, the effective bandwidth. Two questions follow. If each bandwidth carries an uncertainty of a few tenths of an eV, how far apart must two layers be before that number can tell them apart? And when a polar displacement changes both the bandwidth and the Curie temperature, can the two measurements together say how much of the change in Curie temperature goes through the bandwidth?

The first answer is a count of intervals. The 1Sr and 1Ca values, 2.8 and 2.4 eV, each given $\pm0.2$ eV, meet at exactly 2.6 eV, and any two error radii that add up to 0.4 eV or more leave them indistinguishable by bandwidth alone (Section 1). An assumed $\cos^2(2\phi)$ law turns bandwidths into rotation angles; at 15° the same $\pm0.2$ eV budget corresponds to about 1.89° (Section 2). For the second, a quadratic Curie-temperature trend fixes only the sum of two contributions; one bandwidth measurement at the same displacement separates them when the coupling between bandwidth and Curie temperature is known, and not otherwise (Section 3). Section 4 sets out which of Peng et al.'s published figure data can enter such a test and why they do not yet support a joint inversion. The note sets resolution and identifiability limits; it does not classify phases.

## 1. Bandwidth overlap

Take the comparison values $W_{\mathrm{Sr}}=2.8$ eV and $W_{\mathrm{Ca}}=2.4$ eV from the anchor model (Kim et al., 2023). Their closed radius-0.2 eV intervals are $[2.6,3.0]$ and $[2.2,2.6]$. Their intersection is exactly $\{2.6\}$ eV. More generally, closed intervals of radii $r_s,r_c\ge0$ about these values intersect if and only if $r_s+r_c\ge0.4$ eV. Thus this value is a resolution limit of the specified one-coordinate comparison. A physical phase boundary depends on the complete physical model and further observables.

As a dimensionless comparison at fixed $U=2.3$ eV the common point is $U/W=23/26$. The nominal bandwidth shift of 0.2 eV is $1/13$ of 2.6 eV. A change in $U$ of $23/130$ eV at fixed bandwidth has the same *fractional* size. This is a sensitivity scale, with no implied physical phase transition under that parameter change.

## 2. Conditional angle mapping

On $0\le\phi\le\pi/4$, assume $W(\phi)=W_0\cos^2(2\phi)$ with $W_0=3.5$ eV. Then $W$ decreases and $\phi(W)=\tfrac12\arccos\sqrt{W/W_0}$. The bandwidth values 3.5, 2.8, 2.6 and 2.4 eV, which correspond to the dimensionless ratios $\cos^2 2\phi=1,\ 28/35,\ 26/35,\ 24/35$, map to about 0°, 13.28253°, 15.23518° and 17.04906°. These angles are inverse-model conversions: 13.28253° to the 2.8 eV 1Sr anchor, 15.23518° to the 2.6 eV Mott-insulator boundary, and 17.04906° to the 2.4 eV 1Ca anchor under this calibration.

For angles in radians, $W'(\phi)=-2W_0\sin(4\phi)$. At 15° this gives $|W'|=7\sqrt3/2$ eV/radian, about 0.10581 eV/degree. A ±0.2 eV bandwidth budget translates at this operating point to about 1.89° by local linearization. The finite-angle bounds are obtained by inverting $W(15^\circ)\pm0.2$ with the formula above. The derivative provides a local sensitivity, while the inverse formula handles the asymmetry of a finite interval. Without an independent measured angle these anchor conversions cannot test the angular law.

## 3. Identifiability from two observables

If the observables are smooth and even under signed displacement reversal $\delta\mapsto-\delta$, their leading displacement-dependent term is quadratic when its coefficient is nonzero. In the exact quadratic truncation let
$$
T(\delta)=T_0+(\gamma\kappa+c)\delta^2,\qquad W(\delta)=W_0(1-\kappa\delta^2).
$$
With $T_0,W_0,\gamma$ known, $W_0>0$, $\delta\ne0$, and the second observable independent of $c$, the unique inverse is
$$
\kappa=\frac{W_0-W(\delta)}{W_0\delta^2},\qquad
c=\frac{T(\delta)-T_0}{\delta^2}-\gamma\kappa.
$$
For output order $(T,W)$ and parameter order $(\kappa,c)$, the Jacobian determinant is $W_0\delta^4>0$. With only $T$, the map has a one-dimensional ambiguity because it depends on $\gamma\kappa+c$. With unknown $\gamma$, one additional bandwidth measurement does not distinguish $\gamma$ and $c$. For imperfect observations, errors are amplified as $\delta^{-2}$ in the exact quadratic inverse, and neglected higher-order terms must be propagated.

## 4. Source data and limits

Peng et al. (2024a) report flexoelectric polar displacements and associated optical and magnetic changes in SrRuO3. Their published figure tables motivate the inverse problem (Peng et al., 2024b). In the snapshot used here, Fig. 3b provides nine usable optical points. Fig. 3c has five available experimental values out of the 14 discussed entries and one usable theory-column value. An independent joint inversion would require enough bandwidth and magnetic measurements at matched displacements. The available figure data provide descriptive comparisons and do not establish the physical phase classifier or a joint inversion.

## Acknowledgements

We thank Jeong Rae Kim, Tae Won Noh and their co-authors for the bandwidths of the 1Sr and 1Ca layers and the Coulomb energy from their dynamical mean-field analysis, the inputs to Section 1, and for making the full text with its supplementary figures openly available on arXiv. We thank Wei Peng, Daesu Lee, Tae Won Noh and their co-authors for depositing the source data of their Figs. 1 and 3–5 on figshare; Section 4 uses the Fig. 3 tables.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## References

- Kim, J. R., Sohn, B., Lee, H. J., Lee, S., Ko, E. K., Hahn, S. et al. (2023). Heteroepitaxial control of Fermi liquid, Hund metal, and Mott insulator phases in single-atomic-layer ruthenates. *Advanced Materials* 35, 2208833. [doi:10.1002/adma.202208833](https://doi.org/10.1002/adma.202208833); preprint [arXiv:2203.04244](https://arxiv.org/abs/2203.04244)
- Ko, E. K., Hahn, S., Sohn, C., Lee, S., Lee, S.-S. B., Sohn, B. et al. (2023). Tuning orbital-selective phase transitions in a two-dimensional Hund's correlated system. *Nature Communications* 14, 3572. [doi:10.1038/s41467-023-39188-9](https://doi.org/10.1038/s41467-023-39188-9)
- Peng, W., Park, S. Y., Roh, C. J., Mun, J., Ju, H., Kim, J. et al. (2024a). Flexoelectric polarizing and control of a ferromagnetic metal. *Nature Physics* 20, 450–455. [doi:10.1038/s41567-023-02333-8](https://doi.org/10.1038/s41567-023-02333-8)
- Peng, W., Park, S. Y., Roh, C. J., Mun, J., Ju, H., Kim, J. et al. (2024b). Flexoelectric polarizing and control of a ferromagnetic metal: source data for Figures 1, 3, 4 and 5. figshare dataset. [doi:10.6084/m9.figshare.22586689.v1](https://doi.org/10.6084/m9.figshare.22586689.v1)
