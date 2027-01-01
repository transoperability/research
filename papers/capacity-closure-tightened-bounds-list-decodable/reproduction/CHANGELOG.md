# Changelog

## [1.0.8] - 2027-01-02
### Fixed
- **Open Questions follow-up 2 (admissibility of `rho`):** Added the missing `m | (rho - 1)` condition from Theorem 1B. Using `rho_opt = p^{e * ceil(B_log / e)}` with `e = ord_m(p)` and `log_p m < e < m`, replaced the single claimed leading coefficient of `log log_p(q^m)` with the proved interval `[24 log_2 r_inf / eps, 48 log_2 r_inf / eps]` (`[860.39, 1720.78]` at `eps = 1/10`), and sharpened the open question to how small `e` can be made by choosing the `a` primes in `(D, 2D]` (post-release review).
### Changed
- **Genus thresholds (Theorems 1B, 3, 4 & Abstract):** Applied the explicit `C(12) = 1885/432` bound directly, tightening the baseline threshold from `20` to `1885/108` (`~17.45`) and the combined Theorem 1B threshold from `10` to `1885/216` (`~8.73`), keeping explicit `1/n` margins.
- **Verifiers (`CHECK 1`):** Enforced Theorem 1A's strict saving (`zc_l <= xyz_l - 1`) in both the Python and ISO C99 verifiers and updated the stale `12`→`13` pair comment in Python.
- **Metadata & Lean header:** Added prior public version `v1.0.7` (`10.5281/zenodo.25871873`) to `README.md` and `CITATION.cff`; annotated the bundled Lean header verbatim noting it was not re-compiled for this release.

## 1.0.7-rc1 — January 2, 2027
- **Post-release review branch merge and correction (above v1.0.6, `10.5281/zenodo.25870252`; merges corrections from v1.0.5, `10.5281/zenodo.25860993`):**
  - Fixed the Theorem 2 binomial-moment proof step: replaced `(L+1)(2^L - 1 - L)` with `(L+1)(2^L - 1)` so `(L+1)(2^L - 1) - (2^{L+1} - L - 2) = (L-1)2^L + 1` holds identically (verified for `L = 1..30`).
  - Restored the fixed-alphabet qualifier on integer-$X$ optimality in the Key idea box (`optimal over any fixed alphabet`, citing `agl` and the Plotkin bound for `X = 1`).
  - Restored the full scope of the fixed-$L$ attribution in Theorem 1B (`all codes, not only AG codes`, with radius `L/(L+1)(1-R-eps)`).
  - Clarified the asymptotic regime of $O_\tau$ in Theorem 2 (`as eps -> 0 with tau fixed`).
  - Updated Open Questions follow-up 2 so `eventually` explicitly covers `D_comb = (a+1)^4`, fixed the smallest admissible `rho` definition, and added the exact leading coefficient `(24 log_2 r_infty / eps) * (log(1/tau) / tau) * (1 + o(1))` (approx. `860.39` at `eps = 1/10`, noting slow convergence).
  - Added the explicit `1/n` genus-threshold margins `809/1728 < 1/2` (baseline) and `809/864 < 1` (combined) at the end of Theorem 4's proof, and noted `(using n >= aq >= a)` in Theorem 1B's automorphism bound.
  - Fixed a minor typo in the Verification bullet (`CROSS_LANG_XDIFF=0` -> `CROSS_LANG_DIFF=0`).
  - Updated `README.md` (removed stale `25858441` duplicate line and mismatched deposited-PDF hash) and `CITATION.cff` (restored concept and prior public version `identifiers:`; omitted top-level `doi:` and page-1 own-DOI banner for the release candidate).
  - Verifier scripts and bundled Lean 4 file are unchanged from `1.0.6`.

## 1.0.6 — January 1, 2027
- **Version bump above public `1.0.5` and editorial tightening (concept `10.5281/zenodo.25819485`):**
  - Renamed release candidate from `1.0.4-rc3` to `1.0.6` so it sits strictly above the newest public version `1.0.5` (updating folder, PDF/ZIP names, `paper/main.tex`, `CITATION.cff`, `README.md`, and `CHANGELOG.md`).
  - Shortened the abstract below 200 words (167 words) while preserving all exact ranges and theorem statements in the body.
  - Removed secondary `"as cited in [xyz2026]"` parentheticals from bibliography entries `[cz]` and `[st]`.
  - All theorems, proofs, verifier scripts, and the bundled Lean 4 file are unchanged from `1.0.4-rc3`. Note: public `1.0.5` (`10.5281/zenodo.25860993`) was prepared on a separate branch; its body corrections (binomial-moment proof step, fixed-alphabet qualifier, fixed-$L$ attribution scope, $O_\tau$ regime, `CITATION.cff` identifiers) are re-applied in `1.0.7-rc1` and were not all present in `1.0.6`.

## 1.0.4-rc3 — January 1, 2027
- **Post-release review update (above v1.0.3, `10.5281/zenodo.25858441`):**
  - Clarified in Open Questions (follow-up 1) that `C_d` is the sole source of doubly-exponential growth of the degree threshold `D` (not of `q^m`, since `m` is a product of `a >= 1/eps` primes larger than `D`).
  - Settled the `tau -> 0` scaling of `D_comb` (`(a+1)^4 = Theta_eps(tau^{-4})`) and `log log_p(q^m) = Theta_{eps,p}(tau^{-1} log(1/tau))` directly from the paper's formulas in Open Questions (follow-up 2 and Open item (2)) and the Key idea box, narrowing the open problem to making `log_p(q^m)` polynomial in `1/tau`.
  - Bumped version to `1.0.4-rc3`. All verifier scripts and Lean 4 file are unchanged from `1.0.4-rc2`.

## 1.0.4-rc2 — January 1, 2027
- **Scope and formatting update (above v1.0.3, `10.5281/zenodo.25858441`):**
  - Replaced `universally` in Abstract and Theorem 3 with the exact modulus hypothesis (`for every squarefree odd modulus m = prod_{j=1}^a p_j with a >= 1 and p_j not dividing p`).
  - Removed the page-1 own-DOI banner for the release candidate.
  - Moved the standardized `Use of AI tools.` paragraph to be the last unnumbered paragraph immediately before References.
  - Added Crossref DOI `10.1145/73007.73010` to Goldreich and Levin (STOC 1989).
  - Bumped version to `1.0.4-rc2`. All verifier scripts and Lean 4 file are unchanged from `1.0.4-rc1`.

## 1.0.4-rc1 — January 1, 2027
- **Post-release review correction (above v1.0.3, `10.5281/zenodo.25858441`):** Restored the missing exponent $d$ on $(2/\eta)^d$ inside Theorem 3.2's combinatorial degree threshold of Xing–Yuan–Zhu (`arXiv:2612.40389v1`, `list-size-bound.tex`): $\max_{1\le d<r}\lceil(2d/\eta)\binom{\lfloor(2/\eta)^d\rfloor+1}{d+1}\rceil$ with $\eta=\epsilon/2$, $r=\lceil 8/\epsilon\rceil$ ($\log_2 D$ grows like $64\,\epsilon^{-2}\log_2(4/\epsilon)$ rather than $4/\epsilon + O(\log(1/\epsilon))$). Updated Abstract, Key idea, Theorem 2 scope paragraph (including both numeric baselines: at $\epsilon=1/2$, $d=3$ term $24\binom{513}{4}=68{,}450{,}780{,}160$ and max at $d=15$ with $\log_2 D\approx 682.7$; at $\epsilon=1/10$, max at $d=79$ with $\log_2 D\approx 33{,}251$; plus $(a+1)^4=76^4=33{,}362{,}176$), and Open Question 1. Replaced `verify_xing_yuan_zhu_2612_40389_exact.py`, `verify_xing_yuan_zhu_2612_40389_c99.c`, and `xing_yuan_zhu_2612_40389_certificates.lean` with the corrected `CHECK_2` / `t08` baseline (`24*C(513,4) = 68450780160`).
- **Release-candidate hygiene:** Bumped version to `1.0.4-rc1`, removed top-level `doi:` from `CITATION.cff`, and updated `README.md` prior public versions line.

## 1.0.3 — January 1, 2027
- **Honest combinatorial degree threshold (Must-Fix 1):** Replaced the overclaimed `(2/eta)^{Theta(r^2)} -> O(r2^r/eps)` wording in Abstract, Key idea, Theorem 2, Scope, and Open Questions with the actual Xing–Yuan–Zhu Section 5.1 formula `max_{1<=d<r} ceil((2d/eta) C(floor(2/eta)+1, d+1))` (`log_2 D = 4/eps + O(log(1/eps))`) vs. `D_comb = O_tau(r2^r/eps)` (noting that `(a+1)^4` can dominate, with exact examples at `eps = 1/2` and `eps = 1/10`). Removed the uncited `24 * C(513, 4)` comparison from the Python verifier, C99 verifier, and Lean `t08`, replacing it with `24 * C(9, 4) = 3024` (and max `4032`).
- **Table 1 boundary row (Must-Fix 2):** Fixed `R=0.90, eps=0.10` (`X=0`) to `L* = 0`, `XYZ Thm 3.2 = 2`, `Thm 1B Fixed Hit = 1 (L*+1, 1-R=eps)`, and added `(90, 10)` to both Python and C99 verifiers (13 cases).
- **Undefined symbols (Must-Fix 3):** Defined/referenced `R=k/n`, conditions (i)–(iii), and Theorem 3.2's `D` lower bound in Theorem 1A; `1 <= d < r` and `T_d, v_d, C_d` in Theorem 2 Scope; `eta = eps/2` and `gamma, eps` in Theorem 3 item 2; and `eta = eps/2` in Theorem 4.
- **Subset selection & Section 3 adaptation (Must-Fix 4):** Tightened Theorem 1B's bound to `L <= r - 2 < r - 1` with explicit subset selection `L' = floor(X/(1-tau)) + 1 <= r - 1`; added subset step `L_0 < 8/eps <= r` in Theorem 1A; added explicit paragraph adapting conditions (ii)–(iii), Theorem 3.1's equation count, and the `16 -> 1885/432` genus constant swap in Theorem 1B.
- **Post-review Open Question update:** Moved the integer-`X` `+1` additive gap from Open Questions to `Settled by earlier work` citing Alrabiah–Guruswami–Li (SODA 2024, `arXiv:2308.13424`) and the Plotkin bound, and added the `tau -> 0` scaling question for `D_comb` and the alphabet exponent.
- **Recommended upgrades:** Made C99 verifier CLI fail-closed (`--negative` outside `{1..4}` and extra args exit 2 on `stderr`) and aligned `CHECK_5` `r_val` to `cdiv_i64`; corrected Lean `t11` docstring, Lean header version, and Python line 200 comment to `25945920 / 90090 / 288x`; fixed Chen–Zhang title plural (`Bounds`) and counting attribution; added `e = ord_m(p) <= phi(m)` justification in Theorem 1B, cited `agl` for fixed-`L`, and added the `rho`-dependent genus constant remark `C(rho) = 4(1+1/rho)(1+1/rho^2)`.

## 1.0.2-rc1 — January 1, 2027
- **Theorem 1B, 2, 3 hypotheses (Must-Fix 1):** Added full Section 5.1–5.3 construction hypotheses directly in Theorem 1B ($a$ distinct primes $p_1 < \dots < p_a \in (D, 2D]$ different from $p$, $m = \prod p_j$, $\rho$ a power of $p$ with $m \mid (\rho - 1)$, $q = \rho^2$, $n \ge \max\{aq, \lceil 2/(\gamma\epsilon) \rceil\}$), referenced $\alpha_2, r, a$ from Theorem 1B in Theorem 2, and added the $D, p_1, \dots, p_a$ fixing and $n \ge aq_{\mathrm{opt}}$ / $N$ recomputation clause to Theorem 3.
- **Counting step & binomial-moment proof (Must-Fix 2):** Inserted the 3-line derivation of $(L'+1)(k+\epsilon n) \le n + L'(k+\tau\epsilon n)$ from $\sum_i |S_i| \le n + L'B + L'|E|$ handling $L' \ge 1$ subsets (including $\lfloor X/(1-\tau) \rfloor = 0$ via $L'=1$), added the full algebraic proof of $\sum_{t=1}^L t\binom{L+1}{t+1} = (L-1)2^L + 1$ in Theorem 2, and replaced the uncited `> 10^{10}` comparison with the exact formula evaluation $16((3-1)2^3 + 1) = 272$ at $L=3, \alpha_2\epsilon = 1/16$.
- **Bibliography corrections (Must-Fix 3):** Replaced Brakensiek et al. with Brakensiek–Dhar–Gopi–Zhang (STOC 2024, arXiv:2310.12898), Chen–Zhang with *Explicit Folded Reed--Solomon and Multiplicity Codes Achieve Relaxed Generalized Singleton Bound* (STOC 2025, arXiv:2408.15925), Alrabiah–Goyal–Guruswami title with *Explicit Reed--Solomon Subspace Designs: Optimal List and Line Decoding* (arXiv:2610.36215), added Goldreich–Levin (STOC 1989, pp. 25–32), and clarified the source of $(|T|-1)w \le Bd + (|T|-d-1)w$ in Open Question 1.
- **Claim scoping (Must-Fix 4):** Distinguished uniform $(1+\delta)X$ over $p^{O_{\epsilon,\delta}(1)}$ from fixed-$(R,\epsilon)$ exact $L^*$ hits (requiring $\tau < 1 - X/L^*$) across Abstract, Key idea, and Open Questions Settled; removed the undefined Section 4 decoding parenthetical from Theorem 1B.
- **Recommended upgrades & hygiene:** Hardened `verify_xing_yuan_zhu_2612_40389_exact.py` CLI (`--negative` outside `{1,2,3,4}` exits 2 on stderr) and aligned `CHECK_5`'s `r_val` to `ceil_div`; added CRT and ratio one-line proofs in Theorem 3; added the boundary row $R=0.90, \epsilon=0.10$ ($X=0$) to Table 1; removed the page-1 own-DOI banner and top-level `CITATION.cff` `doi:`; updated `README.md` version and page count.

## 1.0.1 — 2026-12-31
- Released as 1.0.1: version 1.0.0 was already published (10.5281/zenodo.25819486); this is candidate 1.0.0-rc2 under the next version number.
- Pre-flight formatting and metadata patch only (zero changes to mathematical statements, proofs, or verifier code):
  - Blocking #1: Changed cover date format from `31 December 2026` to `December 31, 2026`.
  - Blocking #2: Removed line-break split inside `xing_yuan_zhu_2612_40389_certificates.lean` so the full filename appears intact in extracted PDF text.
  - Standardized the four-line house author signature.
  - Added Crossref DOIs for Brakensiek–Gopi–Guruswami (`10.1145/3564246.3585128`), Garcia–Stichtenoth (`10.1006/jnth.1996.0147`), and Shangguan–Tamo (`10.1145/3357713.3384295`); updated Xing–Yuan–Zhu date to `December 24, 2026`.
  - Synchronized `Keywords:` across page 1, PDF `pdfkeywords`, and `CITATION.cff` (`Garcia-Stichtenoth tower`).
  - Added structured `Settled · Open · Decisive step · Start here` block in `Open Questions`.

## 1.0.0 — 2026-12-31
- Initial release establishing the zero-change `16/9` sharpening of Theorem 3.2 (Theorem 1A), decoupled slack closure to `(1 + delta)X` uniformly over `n`-independent alphabets `p^{O_{eps,delta}(1)}` and exact `L*` at non-integer `X` (Theorem 1B), standalone combinatorial degree-threshold collapse to `O(r 2^r / eps)` (Theorem 2), Carmichael-order alphabet exponent compression (Theorem 3), and tightened Kummer-Garcia-Stichtenoth Hurwitz genus constant `1885/432 < 5` (Theorem 4) relative to arXiv:2612.40389v1.
- Bundled pure-Python exact rational verifier, ISO C99 cross-check verifier, and Lean 4 certificate file.
