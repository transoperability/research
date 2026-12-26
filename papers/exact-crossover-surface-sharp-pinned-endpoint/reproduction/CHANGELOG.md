# Changelog

## 1.0.3 (23 December 2026)
- Post-release review alignment: unified version headers, `README.md`, `RUN_RECORD.txt`, `CHANGELOG.md`, and `CITATION.cff` to `1.0.3` (23 December 2026) and `doi:10.5281/zenodo.25552844`.
- Scoped the abstract's crossover-surface statement to the part lying in $\mathcal{C}_{\mathrm{out}}$, referencing the converse negative control in Section 3.
- Added Klaassen, Mokveld, and van Es (2000, `doi:10.1016/S0167-7152(00)00090-0`) to Section 1 and the bibliography alongside Pearson (1916), contrasting unimodal skewness–kurtosis bounds with compact-support pinned-endpoint duality, plus a descriptive-label note for companion Zenodo entries `[3]–[6]`.
- Added geometric interpretation of $a_M < M/3 \iff 3v + 3M^2 > 8Md$ in the abstract and Theorem 1, explicitly named the slack-failure wedge $a < b < a + 2a^2/M$ in the Figure 1 caption, and clarified that `--negative` is a single P1 falsification check separate from the main-pass converse negative control.
- Updated `README.md` checksum command from `SHA256SUMS.txt` to `SHA256SUMS`, removed branding keywords from `pdfkeywords` and `CITATION.cff`, added both websites (`transoperability.com` and `transoperability.org`), adopted the four-part `Open Questions` structure (`Settled.`, `Open.`, `Decisive step.`, `Start here.`), and standardized `Acknowledgments` and `Use of AI tools.` wording.
## 1.0.2 (22 December 2026)
- Released as 1.0.2: version 1.0.1 was already published (10.5281/zenodo.25501556); this is candidate 1.0.1-rc2 under the next version number.
- Post-release review fix in Theorem 1 (last sentence) and its proof: separated the necessary direction from the converse by requiring $(d,v,\gamma_{\mathrm{cross}}) \in \mathcal{C}_{\mathrm{out}}$ with $a_M$ the root of the cubic selected in (1), while keeping $a_M < M/3 \iff 3v + 3M^2 > 8Md$ unchanged.
- Qualified the abstract's crossover-surface phrasing to the part lying in $\mathcal{C}_{\mathrm{out}}$, and tightened the Theorem 2 proof parenthetical domain note to $0 < a < M$.
- Added the exact rational converse negative control ($M=1$, $d=9/20$, $v=17/48$, $a_M=1/4$, $\gamma_{\mathrm{cross}}=47/144 \notin \mathcal{C}_{\mathrm{out}}$, $p_2 < 0$) to `verify_kurt_pinned_crossover.py` (`CROSSOVER_CONVERSE_NEGATIVE_CONTROL=1/1`, `SUMMARY=4/4`).

## 1.0.0 (21 December 2026)
- Proved the exact quadratic crossover surface $K(a)=0$ and explicit $\gamma_{\mathrm{cross}}(d,v;M)$ where the unconstrained outer-regime kurtosis minimizer reaches the compact support boundary $x = M$.
- Proved sharp pinned-endpoint duality on $\mathcal{D}_M^{\mathrm{pin}}$ via piecewise-quartic slack factorization with closed-form fourth root $r(a,b,M) > M$ and exact excess factorization for $r - M$.
- Proved slack failure ($r < 0$, $S_+(0) < 0$) below $b_{\min}(a,M) = a + 2a^2/M$.
- Added exact rational verifier `verify_kurt_pinned_crossover.py` (standard library `fractions` and `sys` only, dual-mode `-I -B` / `-O` identical, `--negative` exits 1) and illustrative figure generator `raw/make_fig1.py`.
