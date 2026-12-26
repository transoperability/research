---
title: Identifiability and Equal-Mean First-Passage Laws in Compartment Models
author: Henry Chan Jung
keywords: ["compartment models", "identifiability", "first passage", "Laplace transforms", "B2AGI", "Transoperability"]
---

```{=typst}
#align(center)[
  #text(size: 9.5pt)[B2AGI · TRANSOPERABILITY] \
  #text(size: 9.5pt)[ORCID #link("https://orcid.org/0009-0007-6512-3326")[0009-0007-6512-3326]] \
  #v(2pt)
  Version 1.0.1 · 9 December 2026 (first published 9 December 2026) \
  #text(size: 9pt)[_Research note_] \
  #text(size: 8.5pt)[Zenodo record and replay archive: #link("https://doi.org/10.5281/zenodo.24980687")[doi:10.5281/zenodo.24980687]]
]
```

## Abstract

A steady-state compartment model can hide several parallel pathways behind one effective rate. A related ambiguity arises in a sequential waiting-time model: distributing a fixed excess mean across several stages leaves the total mean unchanged, yet alters the variance and the entire Laplace transform. We give sharp variance bounds and a strict Laplace order against an equal-mean reference law. These results are about model identifiability and rely on explicit independence and rate assumptions.

## Context and contribution

Messenger-RNA decay begins with stepwise shortening of the poly(A) tail. In 2018 Jaechul Lim, V. Narry Kim and co-workers showed that this tail is not always pure adenosine: the enzymes TENT4A and TENT4B build mixed tails with intermittent non-adenosine residues, most often guanosine, and a single guanosine is enough to impede the deadenylase complex CCR4–NOT (Lim et al., 2018). In cells depleted of both enzymes, mRNA half-lives fall, so a few non-adenosine residues act as a brake on decay (Lim et al., 2018).

Young-suk Lee, Yevgen Levdansky, Yoonseok Jung, Kim and Eugene Valkov then measured that brake one nucleotide at a time. Their single-nucleotide kinetic models of deadenylation by the reconstituted human CCR4–NOT complex show that one non-adenosine residue slows the reaction by the equivalent of several adenosines and stalls the enzyme at defined positions (Lee et al., 2024), so the time to clear a tail is a sum of stage waits with unequal rates. Such data invite two kinds of simplification: lumping parallel pathways into one effective rate, and summarising a multistage wait by its mean.

This note proves exactly what each simplification loses. Parallel transfer rates are not identifiable from steady compartment levels (Section 1), and a fixed mean delay spread over several stages leaves a variance (Section 2) and a Laplace-transform signature (Section 3) that a mean alone cannot see. A small case shows the effect. Compared with an equal-mean gamma reference, an extra delay of two mean stage waits placed on one stage adds $6/\lambda^2$ to the variance, while the same delay split over two stages adds $4/\lambda^2$. In general an excess mean $D$ spread over $m$ stages adds between $(D+D^2/m)/\lambda^2$ and $(D+D^2)/\lambda^2$, and both ends are attained. The results are stand-alone mathematics; they are not fitted to the cited experiments (Lee et al., 2024; Lim et al., 2018).

## 1. Nonidentifiability of two parallel rates

Consider a two-compartment linear model with constant input $b>0$, loss rates $\gamma,\kappa>0$, and two parallel transfer rates $u,v\ge0$:
$$x'=b-(\gamma+u+v)x,\qquad y'=(u+v)x-\kappa y.$$
Write $\Lambda=u+v$. Its unique equilibrium is $x_*=b/(\gamma+\Lambda)$ and $y_*=\Lambda x_*/\kappa$. Pairs $(u,v)$ on the line $u+v=\Lambda$ are observationally equivalent in equilibrium. Even perfect knowledge of the equilibrium pair identifies at most $\Lambda$ when $b,\gamma,\kappa$ are fixed. In fact the full unperturbed trajectory has the same ambiguity for equal initial conditions, since the two vector fields coincide. It follows that marginal observations of the two states, on their own, cannot causally attribute flux to either pathway.

## 2. Equal-mean waiting times with different variance

Let $N\ge m\ge1$ and let $\lambda>0$. Consider $N$ independent exponential waits with means $1/\lambda$. On $m$ labeled stages, replace the means by $(1+d_i)/\lambda$ for $d_i\ge0$ with $\sum_i d_i=D$. For comparison take a gamma random variable with rate $\lambda$ and shape $N+D$. For noninteger $D$ it is a gamma reference, while for integer $D$ it is a sum of $N+D$ ordinary exponential stages.

The total mean of either law is $(N+D)/\lambda$. Independence and the exponential variance formula give
$$
\operatorname{Var}(T)-\operatorname{Var}(T_0)
=\frac{D+\sum_i d_i^2}{\lambda^2}.
$$
By Cauchy–Schwarz and nonnegativity of the cross products,
$$
\frac{D+D^2/m}{\lambda^2}
\le \operatorname{Var}(T)-\operatorname{Var}(T_0)
\le \frac{D+D^2}{\lambda^2}.
$$
The first equality occurs at $d_i=D/m$ for all $i$. The second occurs when the excess is concentrated on one stage. Both attainments hold for continuous nonnegative allocations. On an integer lattice, write $D=qm+r$ with $0\le r<m$. When two coordinates differ by more than one, moving one unit from the larger to the smaller strictly reduces their squared sum. Thus the exact integer minimum of $\sum_i d_i^2$ is $(m-r)q^2+r(q+1)^2$, attained by $r$ stages with excess $q+1$ and $m-r$ stages with excess $q$, and the maximum is still $D^2$.

## 3. Strict Laplace order

Set $t=s/\lambda>0$. Dividing the transform of the staged waiting time by that of the equal-mean reference gives
$$
\frac{\mathbb E e^{-sT}}{\mathbb E e^{-sT_0}}
=\prod_{i=1}^m\frac{(1+t)^{1+d_i}}{1+(1+d_i)t}.
$$
For $d_i=0$ the factor is one. For $d_i>0$ it exceeds one by strict convexity of $z\mapsto (1+z)^{1+d_i}$ and its tangent at zero. Hence for $D>0$ the two laws differ at every positive transform argument. This order concerns Laplace transforms. A larger transform is compatible with equal means and gives no general pointwise ordering of survival curves.

## 4. Scope and reproducibility

The companion enumerates synthetic integer allocations, checks the extremal formula independently, and verifies strictly ordered rational transform values on a test grid. The equilibrium and waiting-time arguments are stand-alone mathematical results. They do not establish a biological mechanism or fit a particular experimental system.

## Acknowledgements

We thank Young-suk Lee, Yevgen Levdansky, Yoonseok Jung, V. Narry Kim and Eugene Valkov for the single-nucleotide kinetic model of CCR4–NOT deadenylation that motivated Section 2, and Jaechul Lim, V. Narry Kim and their co-authors for the discovery of mixed poly(A) tails that raised the question.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## References

- Lee, Y.-s., Levdansky, Y., Jung, Y., Kim, V. N. and Valkov, E. (2024). Deadenylation kinetics of mixed poly(A) tails at single-nucleotide resolution. *Nature Structural & Molecular Biology* 31, 826–834. [doi:10.1038/s41594-023-01187-1](https://doi.org/10.1038/s41594-023-01187-1)
- Lim, J., Kim, D., Lee, Y.-s., Ha, M., Lee, M., Yeo, J. et al. (2018). Mixed tailing by TENT4A and TENT4B shields mRNA from rapid deadenylation. *Science* 361, 701–704. [doi:10.1126/science.aam5794](https://doi.org/10.1126/science.aam5794)
