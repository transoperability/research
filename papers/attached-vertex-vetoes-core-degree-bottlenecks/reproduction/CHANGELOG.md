# Changelog

## v1.0.1 (2026-12-22)

Following post-release review of v1.0.0:

- Corrected Table 1 for the $N=25$ rows by splitting the exact ILP optimum ($k_{\mathrm{ILP}}$) from the bridge count of the displayed dominating-set allocation ($k = 6$):
  - $P_{19} + C_6$: $k_{\mathrm{ILP}} = 5$, displayed $k = 6$, exact $k_{\min}^{\mathrm{multi}} = 5$.
  - $P_{19} + K_{3,3}$: $k_{\mathrm{ILP}} = 3$, displayed $k = 6$, exact $k_{\min}^{\mathrm{multi}}$ marked as not determined.
  - $K_{1,18} + K_{3,3}$: $k_{\mathrm{ILP}} = 3$, displayed $k = 6$, exact $k_{\min}^{\mathrm{multi}} = 3$.
- Added Remark 1 recording the explicit exact-rational $N=25$ witness wirings and payoff gaps for $k_{\min}^{\mathrm{multi}}(C_6, P_{19}) = 5$ and $k_{\min}^{\mathrm{multi}}(K_{3,3}, K_{1,18}) = 3$.
- Revised Theorem 3 wording to state that the $D = \{19,22\}$, $b(19)=b(22)=3$ rescue of size $k = 6$ is not claimed minimal.
- Removed the duplicate website link and internal header wording in `main.tex`, updated version metadata to `1.0.1`, and added the standard Acknowledgments paragraph.

## v1.0.0 (2026-12-17)

- Initial release.
