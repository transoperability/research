# Run Record — Version 1.0.4 (2026-12-26)

## Build
- Compiler: 3-pass `pdflatex -interaction=nonstopmode main.tex`
- Result: 0 errors, 0 LaTeX warnings, 0 overfull boxes, `Pages:           5` A4
- PDF `Keywords:        spinal overhang, block stacking, heterogeneous block lengths, homogeneous density, rearrangement inequality, top-two symmetry, exact rational arithmetic`

## Verified Source Lines (`paper/main.tex`)
- Line 14: `  pdfkeywords={spinal overhang, block stacking, heterogeneous block lengths, homogeneous density, rearrangement inequality, top-two symmetry, exact rational arithmetic}`
- Line 28: `{\small \href{https://b2agi.com/}{b2agi.com} $\cdot$ \href{https://www.transoperability.com/}{www.transoperability.com} $\cdot$ \href{https://www.transoperability.org/}{www.transoperability.org}}}`
- Line 29: `\date{Version 1.0.4, 26 December 2026\\`
- Line 30: `\small Concept DOI \href{https://doi.org/10.5281/zenodo.25637843}{10.5281/zenodo.25637843} (revises v1.0.0 \href{https://doi.org/10.5281/zenodo.25637844}{10.5281/zenodo.25637844}, v1.0.1 \href{https://doi.org/10.5281/zenodo.25639017}{10.5281/zenodo.25639017}, v1.0.2 \href{https://doi.org/10.5281/zenodo.25641007}{10.5281/zenodo.25641007}, and v1.0.3 \href{https://doi.org/10.5281/zenodo.25643818}{10.5281/zenodo.25643818})\\`
- Line 55 (Theorem 1 left-edge scope): `Equality holds if and only if $X_k = x_{k+1}$ for all $1 \le k \le N$, which uniquely forces $\delta_k = \frac{m_k L_k}{2 M_k}$. At this unique optimum, physical contact ($0 < \delta_k \le L_k/2 < L_k$ for $1 \le k \le N$) and left-edge stability ($X_k = x_{k+1} > x_{k+1} - L_{k+1}$ for $1 \le k < N$) hold automatically.`
- Line 59 (Theorem 1 proof left-edge scope): `Set $s_k := x_{k+1} - X_k \ge 0$ for $1 \le k \le N$, with $M_0 := 0$ and $s_0 := 0$. From $M_k X_k = M_k x_{k+1} - M_k s_k$, subtracting the $(k-1)$-st relation yields $m_k(x_k - L_k/2) = M_k x_{k+1} - M_{k-1} x_k - M_k s_k + M_{k-1} s_{k-1}$. Rearranging gives $M_k(x_k - x_{k+1}) = \frac{1}{2}m_k L_k - M_k s_k + M_{k-1} s_{k-1}$. Dividing by $M_k > 0$ and summing from $k=1$ to $N$ telescopes the left-hand side to $x_1 - x_{N+1} = x_1$ and regroups the slack terms into $-s_N - \sum_{k=1}^{N-1}(1 - M_k/M_{k+1})s_k = -s_N - \sum_{k=1}^{N-1}(m_{k+1}/M_{k+1})s_k$, proving \eqref{eq:slack-id}. Since $m_{k+1}/M_{k+1} > 0$, equality holds if and only if $s_k = 0$ for all $k$, i.e., $X_k = x_{k+1}$, which gives $x_k - x_{k+1} = \frac{m_k L_k}{2M_k}$. Because $0 < m_k \le M_k$ ($1 \le k \le N$) and $L_{k+1} > 0$ ($1 \le k < N$), $0 < \delta_k \le L_k/2 < L_k$ for $1 \le k \le N$ and $X_k = x_{k+1} > x_{k+1} - L_{k+1}$ for $1 \le k < N$ hold automatically.`

## Verification
- `python3 -I -B verification/verify_release.py` -> exit `0`:
  `LENGTH_HETERO_PASS thm1=48 thm2=12 gen_swap=12 thm3=13 table=4 neg_ctrl=3`
- `python3 -I -O -B verification/verify_release.py` -> exit `0`:
  `LENGTH_HETERO_PASS thm1=48 thm2=12 gen_swap=12 thm3=13 table=4 neg_ctrl=3`
- `python3 -I -B verification/verify_release.py --bogus` -> exit `2`
- `python3 -I -B verification/verify_release.py --negative` -> exit `2`
- Standalone exact `fractions.Fraction` check for Remark 4 (`C(L)`) swap identity across all permutations for `N=2..5` (`EXACT_C_SWAP_IDENTITY_OK`) and values for `N=2..8`: `4/3, 47/30, 1103/630, 2399/1260, 2351/1155, 5813299/2702700, 406099/180180`.

## File Hashes (SHA-256)
- `paper/main.tex`: `153b026173bbfbc3b588fd315b55eca9007f34c3f79b1f7f8bd9dbfa7481d378`
- `paper/main.pdf`: `98873d8f0736037b09732f0eb866bf6ab7eb02624d7d3f56dc5a49f05d18382d`
- `verification/verify_release.py`: `ff2a1474986b6777d6aeb3e546567cede0acc3705a5a59afba0c064c1fa1a483`
- `CHANGELOG.md`: `6c5032b9b1b4d22658201b1a0116358fe79e0f2b12e39ea507529203d5c22db4`
- `CITATION.cff`: `9b03e372349fcadd1725ddb07c98d289fe2dcf002e5e381294e87542b15db7d3`
- `README.md`: `91afefe6f1b6d64527dcc072ef9706027372f79d91c9e33b341ef470e6ef99e3`

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25645806
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
