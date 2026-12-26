# Run Record

Version: 1.0.2 (December 2026)  
Scope: Primitive strongly regular graphs with `lambda in {0, 1, 2}` separating Yinan Li's spectral upper bound (`arXiv:2612.15316v1`) from the Lovasz theta function.  
Previous version: 10.5281/zenodo.25350684 (v1.0.1); earlier version 10.5281/zenodo.25333395 (v1.0.0).

## Changes in Version 1.0.2 (2026-12-18 KST)

1. **D1 Proof step (`paper/main.tex`, `verification/verify_srg_li2612_lambda012.py`)**:
   - Supplied the explicit product congruence $\mu(vr+k-r) = k(\mu(r+1)+r(k-1-\lambda)) \equiv f_1 f_2 f_3 \pmod{M}$ ($M = \mu + 2r - \lambda$, $f_1 = r+1$, $f_2 = r^2+2r-\lambda$, $f_3 = r^2+3r-\lambda$) in Theorems `thm:lam1` and `thm:lam2`.
   - Stated the prime-power divisor-product lemma: from $M \mid f_1 f_2 f_3$, $M \mid P$, and $A_i P + B_i f_i = C_i$, each $d_i = \gcd(M, f_i)$ divides $C_i$ and $M \mid d_1 d_2 d_3 \mid C_1 C_2 C_3$ (justifying the product bounds `126`, `72`, `11776`, `12480`, `3456`, `5824`).
   - Added exact verification of $\mu(vr+k-r) \equiv f_1 f_2 f_3 \pmod{M}$ in `verification/verify_srg_li2612_lambda012.py` for $\lambda \in \{1, 2\}$, $1 \le r \le 20$, $1 \le \mu \le r(r+1)+3$.
2. **D2 Release record reconciliation (`README.md`, `RUN_RECORD.md`)**:
   - Updated version header to `Version 1.0.2` and `Previous version:` to `10.5281/zenodo.25350684 (v1.0.1); earlier version 10.5281/zenodo.25333395 (v1.0.0).`.
   - Removed stale `SOURCE_DATE_EPOCH=1765900000` (`2025-12-16`), incorrect `340,964 bytes` size line, duplicate `Version 1.0.1` header, self-referential wording, and the inaccurate Tectonic-DOI rebuild rationale (DOI line is unconditionally printed on page 1 of `paper/main.tex`).
   - Recorded actual deposited v1.0.1 PDF metadata (`10.5281/zenodo.25350684`): `xdvipdfmx (0.1)`, `7 pp.`, A4 (`595.28 x 841.89 pts`), `136,860` B, CreationDate `2026-12-17 22:13:45 UTC`, SHA-256 `b1664defd95dda13f6267689692d15d6ecbc1f09ee7f6e55d746b6cc585550df`.
3. **R1 (`verify_ast_hygiene`)**: Switched to `with open(__file__, "r", encoding="utf-8") as fh:` so stderr is `0` bytes under `-W error`.
4. **R2 (Lean 4 note)**: Updated `paper/main.tex`, `README.md`, and `RUN_RECORD.md` to note that `lean/SrgLiSpectralClassification.lean` was not run in this build environment, while an independent audit compiled it cleanly under Lean 4.35.0 (`rc=0`, empty stderr, 0 `sorry`/`native_decide`, 13 `#print axioms`).
5. **R3 ($C_5$ check)**: Added exact integer cross-multiplication verification for $C_5 = \mathrm{srg}(5,2,0,1)$ in $\mathbb{Q}(\sqrt{5})$ showing $g + (g+1)\delta = 2 + 3\sqrt{5}/5 > \sqrt{5} = \vartheta(C_5)$.

6. **F1 Attribution fix (citation-only, `paper/main.tex`)**: Updated Abstract and §2 Li bullet so Li (`arXiv:2612.15316v1`) is credited with introducing the upper bound $O(G)$ and proving $\Theta_{\mathrm{EA}}(G) \le O(G) < \vartheta(G)$ for the McLaughlin graph and the point graphs of $Q^-(5,q)$, rather than the general SRG spectral form $\Phi_G(-1/r)$ (which is this paper's Eq. (2)).
7. **F2 Reference title fix (`paper/main.tex`, `[6]`)**: Updated Podestà--Videla (`arXiv:1812.03332`) title to *The spectra of generalized Paley graphs of $(q^\ell+1)$-th powers and applications*.

## Current Build Record (`paper/main.pdf`)

- Tool: `pdflatex` (3 passes), 0 warnings, 0 errors, 0 overfull boxes
- Creator: `LaTeX with hyperref`
- Producer: `pdfTeX-1.40.24`
- PDF version: `1.5`
- CreationDate / ModDate: `2026-12-18 03:41:53 UTC`
- Pages / size: `7 pages`, A4 (`595.276 x 841.89 pts`), `357,331` bytes
- SHA-256: `8dcf709125cbb63b6544feddd60aacfc5e79f60e9cd47d3dd4e36c164fc7edb3`

## Exact-Rational Verifier Output

Commands:
- `python3 -I -B -W error verification/verify_srg_li2612_lambda012.py` (exit `0`, stderr `0` B)
- `python3 -I -B -O -W error verification/verify_srg_li2612_lambda012.py` (exit `0`, stderr `0` B)
- Dual-mode stdout diff: `0` bytes.

Output:
```
SRG_LI2612_LAMBDA012_VERIFY=PASS gates=4/4
  LAM0_KRE4: srg(784,116,0,20) Phi=3481/28 < theta=672/5 K2=0
  LAM1_GAMES729: srg(729,112,1,20) Phi=361/3 < theta=621/5 ratio=1805/1863 gap=522/23
  LAM2_QMINUS53: srg(112,30,2,10) K2=0 unique_small_sep=True
  LAM2_NL9_MIN: srg(11236,963,2,90) Phi=51842/53 < theta=5141/5 R9=259210/272473
  AST_HYGIENE=CLEAN
```

Negative control:
- `python3 -I -B -W error verification/verify_srg_li2612_lambda012.py --negative` (exit `1`)
- Output: `SRG_LI2612_LAMBDA012_VERIFY=FAIL (VERIFICATION_FAILED: INTENTIONAL_NEGATIVE_CONTROL: BH(81) does not separate)`

## Lean 4 Companion File

- `lean/SrgLiSpectralClassification.lean` (393 lines, pure `Init`, zero Mathlib imports, zero `sorry`, zero `native_decide`).
- Not executed in this build environment; compiled cleanly under Lean 4.35.0 in an independent audit (`rc=0`, empty stderr, 13 `#print axioms` verified).

## Historical v1.0.1 Record

- Published version: `1.0.1`, `https://doi.org/10.5281/zenodo.25350684` (base: `v1.0.0`, `10.5281/zenodo.25333395`).
- Deposited PDF metadata: `xdvipdfmx (0.1)`, `7 pp.`, A4, `136,860` B, `CreationDate 2026-12-17 22:13:45 UTC`, SHA-256 `b1664defd95dda13f6267689692d15d6ecbc1f09ee7f6e55d746b6cc585550df`.
- Key v1.0.1 updates: tightened $\lambda=0$ abstract phrasing, added primitivity hypothesis and exact identity $\mu(r+t)(g-k) = [r(r+1)-\mu](t-1)k$ in Proposition 3.1, fixed Lemma 4.1(3) congruence modulus to $\bmod\,\mu$, updated Bondarenko--Radchenko locator to `arXiv:1201.0383v3`.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25367936
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
