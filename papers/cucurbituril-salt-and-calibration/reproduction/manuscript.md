---
title: Salt Competition and Calibration in Cucurbituril Binding Models
author: Henry Chan Jung
keywords: ["cucurbituril", "host-guest binding", "salt competition", "calibration", "B2AGI", "Transoperability"]
---

```{=typst}
#align(center)[
  #text(size: 9.5pt)[B2AGI · TRANSOPERABILITY] \
  #text(size: 9.5pt)[ORCID #link("https://orcid.org/0009-0007-6512-3326")[0009-0007-6512-3326]] \
  #v(2pt)
  Version 1.0.1 · 9 December 2026 (first published 9 December 2026) \
  #text(size: 9pt)[_Research note_] \
  #text(size: 8.5pt)[Zenodo record and replay archive: #link("https://doi.org/10.5281/zenodo.24980697")[doi:10.5281/zenodo.24980697]]
]
```

## Abstract

One nonzero salt concentration can match both a linear and a quadratic competitive-binding model. A second concentration discriminates between the two when their baseline affinity and polynomial forms are fixed. We derive this contrast and show which host-cation factors cancel in paired selectivity. An exact decomposition explains the improvement attainable by retrospective calibration of free-energy predictions. A published CB[7] salt series provides a check at 100 mM and a separate unresolved observation at 10 mM.

## Introduction

Cucurbit[n]urils are rigid rings of $n$ glycoluril units: a hydrophobic cavity closed at both ends by a portal of carbonyl oxygens. Until 2000 the only known member was cucurbit[6]uril, and work on the family was held to that one cavity size (Lee et al., 2003). That year Kimoon Kim and co-workers reported the synthesis, isolation and X-ray crystal structures of the five-, seven- and eight-unit homologues CB[5], CB[7] and CB[8] (Kim et al., 2000). The two hosts in this note, CB[7] and CB[8], come from that work, and both have since served as test hosts in the SAMPL blind challenges for computed binding free energies.

The carbonyl portals that grip a cationic guest also attract the metal cations of the buffer, so a measured affinity depends on salt. One CB[7] pair binds with $7.2\times10^{17}$ M$^{-1}$ in pure heavy water but $1.9\times10^{15}$ M$^{-1}$ in 50 mM sodium acetate buffer, about 380 times more weakly (Cao et al., 2014). Buczkowski followed CB[7] and the cationic form of the drug gemcitabine across sodium chloride concentrations and traced the loss of binding to sodium ions at the portals (Buczkowski, 2022). Blind challenges, by contrast, compare computed free energies with measurements in one fixed buffer, and the SAMPL8 overview found empirical corrections to the predictions to be one way to gain accuracy (Amezcua et al., 2022). Two questions follow: how many salt concentrations a competition model needs before the data can test it, and how much of a prediction error a single shared correction can remove.

One concentration cannot tell a one-site from a two-site competition model; a second can, once the salt-free affinity and the form of the model are fixed (Section 1). Free-host factors cancel in the selectivity between two guests, bound-state factors need not, and two concentrations can miss a reversal of selectivity (Section 2). The mean-squared error of a set of predictions splits exactly into a shared offset and a ranking part, and only the offset can be fitted away (Section 3). Section 4 turns to data. In Buczkowski's seven-concentration CB[7]–gemcitabine series the simplest empty-host competition model fails: with the 0, 10 and 100 mM points together it allows at most about 1110 M$^{-1}$ at 100 mM, where 2010–2150 M$^{-1}$ is measured, and without the 10 mM point the sodium constant that fits the other six is 8.0–11.9 times smaller than the value measured directly by calorimetry. In the SAMPL8 CB[8] benchmark no ranked submission falls below 1 kcal/mol, even after its own mean error is removed. The note locates these disagreements; it does not explain them.

## 1. Salt competition and stoichiometry

For free salt concentration $c\ge0$, suppose a free host has partition polynomial $P(c)=1+K_1c+K_1K_2c^2$, with nonnegative coefficients, and the guest complex has no additional cation binding. In the dilute-guest equilibrium limit the binding constant is $K_a(c)=K_a(0)/P(c)$, by dividing the concentration of guest-bound host by the total concentration of free host and its cation-bound states. Apparent reduction $r=K_a(0)/K_a(c)>1$ at one $c>0$ can fit either $P_{\mathrm{lin}}(c)=1+Kc$ or $P_{\mathrm{sym}}(c)=(1+kc)^2$. The fitted products are $Kc=r-1$ and $kc=\sqrt r-1$, so the predictions at twice $c$ are
$$P_{\mathrm{lin}}(2c)=2r-1,\qquad P_{\mathrm{sym}}(2c)=(2\sqrt r-1)^2.$$
Their difference is $2(\sqrt r-1)^2>0$. This is a model discriminator, conditional on the common baseline and the assumed partition polynomials. Cao et al. report affinities of $7.2\times10^{17}$ M$^{-1}$ in pure heavy water and $1.9\times10^{15}$ M$^{-1}$ in 50 mM sodium acetate buffer in heavy water (Cao et al., 2014). Using their nominal ratio $r=7200/19$ as an illustrative calibration gives predicted reduction factors of $14381/19$ (about 756.89) and about 1438.92 at twice the modeled concentration. The corresponding free-energy difference at 298.15 K is about 3.52 kcal/mol. These doubling calculations assume the model and do not isolate a causal sodium-only effect from the buffer comparison.

## 2. Cation factors and selectivity

Allow the bound complex for guest $i$ to carry a positive polynomial $Q_i(c)$, with $P(c)$ common across guests in the same buffer. Then $K_i(c)=K_i(0)Q_i(c)/P(c)$, and
$$
\Delta\Delta G_{ij}(c)=-RT\log\!\frac{K_i(0)Q_i(c)}{K_j(0)Q_j(c)} .
$$
This yields exact cancellation of free-host factors in paired comparisons. Bound-state terms survive when their ratio differs from one. Two concentrations can miss a selectivity reversal. Suppose each bound state binds at most two cations with nonnegative coefficients, and $A_i=Q_i(c_0)$ is known at a reference concentration $c_0>0$. With $u=c/c_0$, the attainable values of $Q_i(c)$ form exactly the interval
$$L_i=1+(A_i-1)\min(u,u^2)\le Q_i(c)\le U_i=1+(A_i-1)\max(u,u^2),$$
since the linear and quadratic contributions share the fixed total $A_i-1$ at $u=1$. Hence the sharp range of the selectivity is $\frac{K_1(0)}{K_2(0)}[L_1/U_2,\,U_1/L_2]$; when it contains one, both orderings are realisable. A strictly positive witness: take $K_1(0)/K_2(0)=6/5$ and $A_1=A_2=2$, and give one guest $Q=1+0.9u+0.1u^2$ and the other $Q=1+0.1u+0.9u^2$. Both assignments reproduce the same data at $0$ and $c_0$, yet at $2c_0$ the selectivity is $4/5$ in one world and $9/5$ in the other. The witness is mathematical and makes no claim that an observed host realises it.

## 3. What an offset can fix

For signed errors $e_j$, let $\bar e=n^{-1}\sum_j e_j$. Expanding the square gives $\mathrm{RMSE}^2=\bar e^2+n^{-1}\sum_j(e_j-\bar e)^2$ since the centered errors sum to zero. For $\bar e=2.2$ and centered RMSE $1.00$ kcal/mol, the uncorrected RMSE is $\sqrt{5.84}$ (2.416–2.417). Subtracting the same fitted offset leaves ranking unchanged. If the offset is estimated from the same evaluation set, the reduction is retrospective. A prediction study would fit that offset on separate data or prespecify it.

## 4. Seven-concentration series and model scope

The published CB[7]–gemcitabine series is a within-host comparison (Buczkowski, 2022). In the transcribed table, the salt labels refer to added NaCl. The zero-added-salt reference contains buffer, and the table's nominal total sodium is added NaCl plus 12.3 mM. Under the empty-host-only model the reciprocal $q=1/K_a$ is convex in the nominal concentration. The 0, 10 and 100 mM observations therefore require $q(100)\ge10q(10)-9q(0)$. Using the interval endpoints in the most favorable direction gives $q(100)\ge 10/5470-9/9710>0$. This permits at most $5311370/4787$ M$^{-1}$ at 100 mM (about 1109.54), compared with the measured interval of 2010–2150 M$^{-1}$. The exclusion explicitly uses the 10 mM anchor.

After omitting that observation, the linear reciprocal model $K_a(c)=19815/(1+76.46c)$, with $c$ in molar units of nominal total sodium, falls inside all six remaining tabulated intervals, with $\chi^2=1.64$ over four degrees of freedom. It predicts approximately 7325 M$^{-1}$ for the omitted point, outside 5150–5470 M$^{-1}$. Thus the six remaining intervals alone do not exclude this empty-host model. The intervals here use the table's reported plus/minus values as bounds. The calculation establishes interval compatibility, without assigning a sampling significance or diagnosing the anomalous point. A sharper tension concerns the cation constant itself. Over the six retained intervals, a linear model is feasible exactly for $K_1$ between about 68.7 and 89.6 M$^{-1}$ (in nominal total sodium), whereas Buczkowski reports $770\pm50$ M$^{-1}$ for sodium binding to empty CB[7] measured directly by calorimetry in pure water. No value in 720–820 M$^{-1}$ fits the series, and the effective constant is 8.0–11.9 times smaller. Ionic-strength and medium differences between the two measurements are possible causes; this note does not decide between them. The anomaly is also not a transcription slip between the table's two reported quantities: for all seven rows, including 10 mM, $-RT\log K_a$ over the reported $K_a$ interval meets the reported $\Delta G$ interval at 298.15 K (the 10 mM row gives $-21.34$ to $-21.19$ kJ/mol against $-21.3\pm0.1$). The table reports isothermal titration calorimetry fits at 25 °C and pH 4 in formate buffer, as transcribed; the original titration curves were not re-analysed.

The exclusion is not special to a polynomial denominator. The second standard electrolyte-binding form, a constant-exponent counterion-release law $K\propto[\mathrm{Na}^+]^{-Z}$ (Record–Lohman), is also incompatible with the reported intervals: no single $(\log A,-Z)$ line meets the error boxes at the three concentrations $\{0,250,500\}$ mM of nominal total sodium, while every two of them admit one, so $\{0,250,500\}$ is a minimal infeasible set. The local log–log slope is non-constant ($-1.10,-0.58,-0.95,-1.08,-0.70,-1.01$ across the series), so no constant $Z$ fits even the three low-salt boxes. This excludes a different model class from the polynomial-ratio family of Section 2, and a correct description must lie outside both. The companion checks the minimal infeasible set exactly.

In the separate SAMPL8 CB[8] benchmark (Amezcua et al., 2022), the ten ranked submissions have root-mean-square errors of 2.46–6.64 kcal/mol and mean signed errors of $-2.46$ to $+5.97$ kcal/mol. Removing each submission's own mean error, as in Section 3, leaves centered errors of 1.82–4.35 kcal/mol, so none falls below 1 kcal/mol even after a retrospective offset. The figures are recomputed from the challenge's ranked-statistics table (SAMPL8 repository, commit ae85dbd) and included in the companion. A shared offset may change absolute error without improving rank or supporting cross-host transfer. No new blind predictions are claimed.

## Acknowledgements

We thank Kimoon Kim and his co-workers for isolating CB[7] and CB[8], the two hosts studied here (Kim et al., 2000). We thank Liping Cao, Lyle Isaacs and their co-authors for the CB[7] affinities in heavy water and in sodium acetate buffer used in Section 1; Adam Buczkowski for the seven-concentration calorimetric series for CB[7] and gemcitabine and for the sodium-binding constant of empty CB[7], both used in Section 4; Steven Murkli, Lyle Isaacs and their co-authors for the CB[8] binding measurements behind the SAMPL8 challenge (Murkli et al., 2021); and Martin Amezcua, Jeffry Setiadi, Yunhui Ge and David L. Mobley for the SAMPL8 overview and for keeping its measurements and ranked statistics public.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## References

- Amezcua, M., Setiadi, J., Ge, Y. and Mobley, D. L. (2022). An overview of the SAMPL8 host–guest binding challenge. *Journal of Computer-Aided Molecular Design* 36, 707–734. [doi:10.1007/s10822-022-00462-5](https://doi.org/10.1007/s10822-022-00462-5)
- Buczkowski, A. (2022). Thermodynamic study of pH and sodium chloride impact on gemcitabine binding to cucurbit[7]uril in aqueous solutions. *Journal of Molecular Liquids* 345, 117857. [doi:10.1016/j.molliq.2021.117857](https://doi.org/10.1016/j.molliq.2021.117857)
- Cao, L., Šekutor, M., Zavalij, P. Y., Mlinarić-Majerski, K., Glaser, R. and Isaacs, L. (2014). Cucurbit[7]uril·guest pair with an attomolar dissociation constant. *Angewandte Chemie International Edition* 53, 988–993. [doi:10.1002/anie.201309635](https://doi.org/10.1002/anie.201309635)
- Kim, J., Jung, I.-S., Kim, S.-Y., Lee, E., Kang, J.-K., Sakamoto, S. et al. (2000). New cucurbituril homologues: syntheses, isolation, characterization, and X-ray crystal structures of cucurbit[n]uril (n = 5, 7, and 8). *Journal of the American Chemical Society* 122, 540–541. [doi:10.1021/ja993376p](https://doi.org/10.1021/ja993376p)
- Lee, J. W., Samal, S., Selvapalam, N., Kim, H.-J. and Kim, K. (2003). Cucurbituril homologues and derivatives: new opportunities in supramolecular chemistry. *Accounts of Chemical Research* 36, 621–630. [doi:10.1021/ar020254k](https://doi.org/10.1021/ar020254k)
- Murkli, S., Klemm, J., Brockett, A. T., Shuster, M., Briken, V., Roesch, M. R. et al. (2021). In vitro and in vivo sequestration of phencyclidine by Me$_4$cucurbit[8]uril. *Chemistry – A European Journal* 27, 3098–3105. [doi:10.1002/chem.202004380](https://doi.org/10.1002/chem.202004380)
- SAMPL8 repository (samplchallenges), commit ae85dbd (2026). Experimental measurements and ranked statistics for the CB[8] host–guest challenge. [github.com/samplchallenges/SAMPL8](https://github.com/samplchallenges/SAMPL8/tree/ae85dbd542fea45819112200b4247cddb2e1f331)
