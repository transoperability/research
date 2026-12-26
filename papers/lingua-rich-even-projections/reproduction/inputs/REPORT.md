# Projection formulas and verification summary (1.0.9)

For an alphabet of even size $d=2k$, set $s=d-1$ and $m=2d-1$. The letter images begin with $0$. For $1\le r<k$, the images of $2r-1$ and $2r$ are $0r$ and $0rr$. The image of $0$ is $0$ and the image of $s$ is $0k$.

Let $S$ reverse a word and add $k$ modulo $d$ to each letter. To obtain the image of $s+n$ for $1\le n\le s$, append $S(\pi_d(\varphi_m^{n-1}(0)))$ to the preceding image.

## Current status

Ordinary richness and $G$-richness of $\mathbf z_d$ are proved uniformly for every even $d\ge 2$ (Theorem `thm:uniform-richness` and Corollary `cor:uniform-grich`). The uniform zero-free $(2^+)$-power-freeness bound, the all-index scalar residual bound $|z_n|<5/12<g_0\le g_i$ ($n\ge 0$), and the initial $0$-containing bispecial family $\{w_n, S(w_n)\}_{0\le n\le s}$ are proved for every even $d\ge 4$. Completing the return-word comparison across the remaining $0$-containing bispecial factors for $E(\mathbf z_d)=E^*(\mathbf u_{2d-1})$ (even $d\ge 6$) remains open.

Five exact integer/`Fraction` verifiers are bundled in `verification/` (all reject unexpected CLI arguments with exit code `2` and give identical output under `-I -B` and `-I -B -O`); see `RUN_RECORD.md` for their exact pass tokens.
