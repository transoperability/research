# Changelog

## 1.0.7 — 2027-01-01
- Following a post-release review, promoted gap `{112}` closure (`v_3([sigma^112] Q^27) = 10`, closing modulo `3^11` with window `[54,117]` and gaps `{115,116}` closing modulo `3^13`) from Open Question (2) to Settled, broadened Open Question (2) to general `s` top exponent and gap set of `Q_{3^s}(sigma)^27`, updated Decisive step to `v_3(q_k)` for all `k`, and formatted the exact verbatim `Use of AI tools.` statement as a `\paragraph{}` immediately before References.
- Expanded the bundled verifier from `119` to `136` exact integer checks (`passed=136 failed=0`, byte-identical `-I -B` and `-I -B -O`, stdout SHA-256 `9bad32044279e86381eeb8eacfb7f300a2ade5c7ae491d7d37850bb9fcce3950`), adding `jacobian_det_neg16`, `qk_closed_form_mod_MD`, `v3_S9_to_S12`, `v3_q9_to_q12`, `Q9_q6plus_vanish`, `Q3_26_zeros`, `Q6561_*`, `Q19683_*`, and `B17_defect_v3_84`, and narrowed Section 4 to state "All numerical results and checked identities are verified".
- Corrected the modulo-9 recovery count for `Q_9(sigma)^26 mod 9` from `8 of the 12` to `9 of the 13` modulo-3 gaps (`{55,59,63,67,71,75,81,85,89,93,97,101,105}`, leaving `{81,85,89,93}`) in the abstract, Section 2, and Figure 1 caption.
- Added the closed-form 3-adic relation `q_k = 3^(k-4) S_k / 4` (`k >= 4`) and verified `(v_3(S_9), v_3(S_10), v_3(S_11), v_3(S_12)) = (1, 1, 2, 1)` giving `(v_3(q_9), v_3(q_10), v_3(q_11), v_3(q_12)) = (6, 7, 9, 9)`.
- Added modulo-6561 coefficients `(820, 3692, 2234, 3534, 3780, 4050, 405, 3645, 2187)` (`Q^25, Q^26, Q^27` full support `57/57, 59/59, 58/58`) and modulo-19683 (`Q^27` widens to `[54,114]`, `60/61`, single new gap `{112}`) in Section 2 and Open Questions.
- Added the proof of `v_3(B S_1(B) - B^2 e_2(B)) = 5r - 1` for every `r >= 2` (`B = 3^r`; exact valuation `84` at `r = 17`) in Section 3, linked `P_0(B) = -Gamma_3(B)` to Morita (1975), clarified unit-inversion wording (no division by `3`), and split `m = 70` clearly in Table 2 caption.
- Updated Open Questions into `Settled by reduction`, `Settled (shift defect)`, `Open`, `Decisive step`, and `Start here`.
- Moved v1.0.6 (`10.5281/zenodo.25740694`) to prior released versions, omitted unminted v1.0.7 DOI and release date field, removed trailing slash on author URL, and simplified DOI formatting (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.6 (December 28, 2026)
- Added `Q729_*`, `Q2187_*`, `Q243_26_support`, `Q243_27_support_and_gaps`, `Q81_25_gap`, and `v3_S80_S81_S82` checks directly into the verifier so every claim in §2, Table 1, and Open Questions is explicitly checked (`passed=119 failed=0`, stdout SHA-256 `3742101eddfcaa191cd465a963c0ff6fd67b6b15b30b452bcbc35d1bc1ea89b4`).
- Added modulo-$2187$ support results: $q_9 \equiv 1458 = 2\cdot 3^6 \pmod{2187}$ enters at this layer while $q_k \equiv 0 \pmod{2187}$ for $10 \le k < 120$, closing the final singleton gap $\{56\}$ at $[\sigma^{56}]\,Q_{2187}^{27} \equiv 729 = 3^6 \pmod{2187}$ ($v_3=6$) to give full support for $Q_{2187}^{27}$ ($58/58$ on $[54,111]$), $Q_{2187}^{26}$ ($59/59$ on $[52,110]$), and $Q_{2187}^{25}$ ($57/57$ on $[50,106]$).
- Advanced Open Questions (1)–(2) and Decisive step to modulo $6561$, where $q_{10}$ ($v_3 = 7$) first enters.
- Refined Table 1 caption with explicit $v_3(S_{80}) = v_3(S_{81}) = v_3(S_{82}) = 3$, clarified §1 valuation step baseline ($v_3(c_{24}) = 71$), clarified §2 truncation remark ($v_3(q_k) \ge 6$ holds mod $729$ as well), and aligned Reference [4] title with DataCite metadata.
- Updated cover date to December 28, 2026 $\cdot$ Version 1.0.6, prepended Version 1.0.5 (`10.5281/zenodo.25695306`) to Previous versions, removed unminted own-version DOI and trailing URL slash, and removed the trailing period on the visible `Keywords:` line for exact metadata parity.

## 1.0.5 (December 27, 2026)
- Corrected the modulus stated in Open Questions ("Settled") from $3^{82}$ to $3^{79}$ (and added explicit `modulo $M_D = 3^{79}$` in the Abstract): since $v_3(c_{28}) = 81$, the $\sigma^{56}$ coefficient of the difference survives modulo $3^{82}$, so exact closure holds modulo $3^{79}$, matching Theorem 1.
- Added verified modulo-$729$ support results for $Q_{729}(\sigma) = 91\sigma^2 + 47\sigma^3 + 47\sigma^4 + 618\sigma^5 + 135\sigma^6 + 405\sigma^7 + 405\sigma^8$: $Q_{729}^{25}$ attains $55/55$ full support on $[50,104]$, $Q_{729}^{26}$ attains $58/58$ full support on $[52,109]$, and $Q_{729}^{27}$ has $57/58$ nonzero terms on $[54,111]$ with singleton gap $\{56\}$; Open Questions (1)--(2) advanced to modulo $2187$.
- Defined the $v_3$ column in Table 2 caption as $v_3(y_{k_1(m)}) = v_3(y_{k_2(m)}) = m + 12$ ($\ge 82$ at $m=70$).
- Matched the archive top-level folder name to version `1.0.5`, added a cover `Key idea.` box, updated the page-1 DOI line to Concept DOI and prior published versions (1.0.4, 1.0.3, 1.0.2, 1.0.0), and removed legacy page-1 DOI formatting, trailing URL slash, and unminted own-version DOI.

## 1.0.4 (December 27, 2026)
- Completed the $m \ge 28$ vanishing bound in the proof of Theorem 1: $v_3(c_m) = 3m - 3 + v_3(C_{m-1}) \ge 3m - 3 \ge 81$ for all $m \ge 28$, following post-release review.
- Added coefficientwise Hensel uniqueness justification in Section 1 (Jacobian determinant $-16$ at $\sigma = 0$, a $3$-adic unit) and clarified that $S(\sigma) = (P + 2\rho)/4$ follows the convention inherited from preceding layers while its closed-form algebraic origin remains open.
- Updated Open Questions (1) and (2) with independently verified modulo-$243$ results: $Q_{243}(\sigma)^{26} \bmod 243$ maintains complete $56/56$ support on $[52, 107]$, and $Q_{243}(\sigma)^{27} \bmod 243$ has $53$ terms on $[54, 109]$ with gaps exactly $\{56, 82, 106\}$.
- Updated author URL formatting (removed trailing slash and legacy `.org` URL from `README.md`), removed unminted own-version DOI from page 1 and `CITATION.cff`, and added a visible `Keywords:` line matching PDF metadata and `CITATION.cff`.

## 1.0.3 (2026-12-26)
Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25615190`):
- **Quartic factorization & S(sigma) definition (§1):** Corrected the definition of `S(sigma)` to match the verifier exactly. `p_0, r_0, P, R` satisfy `(X^2 + p_0 X + r_0)(X^2 - P X + R) = X^4 + (-20 + 4 sigma) X^3 + (4 + 16 sigma + 2 sigma^2) X^2 + (-4 sigma^2 - 4 sigma^3) X + sigma^4` with `(p_0, r_0, P, R)|_{sigma=0} = (0, 0, 20, 4)`, and `S(sigma) = (P(sigma) + 2 rho(sigma))/4` where `rho^2 = R`, `rho(0) = 2`. Explicitly noted that `S` is not a root of the quartic (`6^4 - 20*6^3 + 4*6^2 = -2880 != 0`).
- **Block product typesetting fix (§1):** Corrected the line-broken `3 \nmid j` subscripts in `F_B(x)` and `P_0(B)` (previously rendered as `3 mid j`).
- **Tower valuation & evaluator scoping (Abstract, Table 2):** Changed `v_3` for `m=70` from `infty` to `>= 82` and explicitly scoped the large-`k` tower values in the abstract as evaluator outputs rather than independently certified values of `y_k`.
- **Catalan valuation progression (§1):** Corrected the explanation for `v_3(c_{27}) = 78` to reflect `v_3(C_{24}) = v_3(C_{25}) = 2` and `v_3(C_{26}) = 0` (valuation steps `3, 3, 1`).
- **Support & truncation notes (§2, Table 1, Fig. 1):** Added upper-degree vanishing justification for `Q_9(sigma)^{26} mod 9` on `[52, 105]` and explained `T_k = q_k = 0 mod 3^{82}` for `k >= 80`.
- **Open Questions & Q81 lift (Open Questions, verifier):** Added verified `Q_{81}(sigma)^{27} mod 81` (`43` terms on `[54,108]`) and `Q_{81}(sigma)^{26} mod 81` (`56/56` full support on `[52,107]`, closing `{81, 85}` at `54` each).
- **Notation & CLI clarification (§3, §4):** Renamed base block index from `m=122` to `n=122` to avoid collision with layer index `m`, and clarified that `--mutate 1|2|3` mutate expected values rather than the computation itself.
- **Metadata & house links:** Added `the legacy secondary domain` to the page-1 author block, added `pdfauthor={Henry Chan Jung}` in `\hypersetup`, replaced non-wrapping DOI formatting macro on page 1, and kept existing record DOIs (`25542820`, `25541867`).
- **Verifier (`104/104`):** Added checks `quartic_factorization_ok`, `rho_sq_eq_R`, `S0_eq_6`, `S0_not_quartic_root`, `v3_C24_C25_C26`, `Q81_27_term_count`, `Q81_27_gaps`, `Q81_26_support`, and `Q81_26_k81_k85`.

## 1.0.2 (2026-12-24)
- Page 1 DOI typesetting fix, heading polish, verifier unchanged from 1.0.1 (`doi:10.5281/zenodo.25615190`).

## 1.0.1 (2026-12-24)
- Added definitions, proofs, CLI mutation switches, companion citations, and `Q_{243}` coefficients.

## 1.0.0
- Initial release (`doi:10.5281/zenodo.25540197`).

### Title & Pre-Release Hygiene Update (1.0.4)
- Shortened the title to 11 plain words ("Complete support modulo 243 and exact closure of a 3-adic series") while keeping the exact series formula, $3^{82}$ modulus, $Q_{243}(\sigma)^{25} \bmod 243$ support, and twin repunit tower details in the abstract.
- Replaced the abstract phrasing "not independently certified" with "unverified outside the evaluator".
- Refreshed `RUN_RECORD.md` with the exact Version 1.0.4 build byte count, SHA-256 checksums, and automated PDF page-count parity and regex hygiene checks.
