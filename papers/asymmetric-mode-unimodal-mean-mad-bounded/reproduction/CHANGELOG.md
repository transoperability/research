# Changelog

## 1.0.3 (2026-12-26)
- Removed an internal negative-control shorthand label from manuscript prose, PDF text, `CHANGELOG.md`, `verification/RUN_RECORD.txt`, and `verification/verify_release.py` (renamed output field to `negative_controls=3/3`).
- Corrected the printed title and fourth author initial of Brockett, Cox, MacMinn, and Shi (2016) to match `doi:10.4236/am.2016.78069` ("Best Bounds on Measures of Risk and Probability of Ruin for Alpha Unimodal Random Variables When There Is Limited Moment Information", *Appl. Math.* 7(8), 765–783, B. Shi).

## 1.0.2 (2026-12-26)
- Scoped the Abstract explicitly to $m_0<\mu$ with $\nu=2\mu-m_0<1$ (reflection $m_0>\mu$ noted), restricted the lower-half two-point law statement from $(0,\mu)$ to $[m_0,\mu)$, and stated that the low-MAD intermediate window $x\in(\mu,a_+)$ remains open.
- Corrected DOI labels on page 1, `README.md`, `CITATION.cff`, and the companion reference to distinguish Paper Concept DOI `10.5281/zenodo.25315023` from Series Concept DOI `10.5281/zenodo.24961794` and previous public version DOI `10.5281/zenodo.25551087`.
- Completed the Theorem 1 proof with explicit sufficiency (convex combinations of extremal laws) and strict uniqueness of both endpoints.
- Replaced the Theorem 2 low-MAD dual majorant argument with the closed-form $\gamma = (1-x)^2(a_+-m_0)^2/(g^2(1-a_+)^2)$ concavity proof on $[x,1]$, plus $a_+$ existence/uniqueness and $p_\mu>0$.
- Added $b_-$ existence/uniqueness and explicit $h(z)>3m_0/8+g_z/2>0$ bound in Theorem 3.
- Added expectile definition and strict-shrinkage compactness argument, Rockafellar-Uryasev CVaR derivation, intermediate survival-probability range, and exact proof of $1-p_1(1-a_+)/(1-m_0)>1-d/(1-\mu)$.
- Scoped the verification paragraph honestly to finite witnesses, grid checks, algebraic identities, and negative controls (3/3 caught), and added Brockett-Cox-MacMinn-Shi (2016) attribution.
- Fixed `README.md` path to `verification/RUN_RECORD.txt` and added all three domains on page 1.

## 1.0.1 (2026-12-23)
Post-release revisions following v1.0.0 (`doi:10.5281/zenodo.25315024`).

## 1.0.0 (2026-12-16)
Initial public release.
