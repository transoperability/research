# Changelog

## 1.0.1 (23 December 2026)
- Following post-release review, softened the Abstract statement of running-average dominance so that constant schedules are covered properly ($S(\mathbf{m}) \ge S_{\mathrm{unif}}(N)$, strictly if $m_1 < m_N$; and $S(\mathbf{m}) \le S_{\mathrm{unif}}(N)$, strictly if $m_1 > m_N$).
- Following post-release review, changed the geometric taper lower bound in Theorem 3(2) eq. (7) and the Abstract from strict inequality (`>`) to weak inequality (`>=`) with equality if and only if $N = 1$ (strict for $N \ge 2$), and added a matching one-line clarification in the proof of Theorem 3(2).
- Added exact rational checks for constant-schedule equality ($N \in \{1, 2, 31\}$) and geometric taper boundary cases ($N = 1$ equality, $N = 2$ strictness for $q \in \{3/2, 2, 10\}$) to `verification/verify_release.py`.
- Added the previous public version DOI reference (`doi:10.5281/zenodo.25314988`), four-part Open Questions section (`Settled.`, `Open.`, `Decisive step.`, `Start here.`), standardized Acknowledgments and AI-use disclosure wording, `CITATION.cff` (`type: article`, version `1.0.1`, omitted release-date field), and updated `README.md`.

## 1.0.0 (16 December 2026)
- Initial release establishing Theorems 1–3, Table 1 benchmarks for $N \in \{20, 24, 28, 30, 31\}$, and exact rational verification script.
