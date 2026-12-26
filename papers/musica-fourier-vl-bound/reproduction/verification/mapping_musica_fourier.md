# Mapping: `FourierVoiceLeadingBound.lean` <-> Tymoczko & Yust (MCM 2019) §3 Correspondence Boundary (`MUSICA`)

STATUS: COMPLETE

## Source Definitions (Primary Text: `vl-dftFINAL-Rev.pdf`, extracted `vl-dftFINAL-Rev.txt`)
- **Dmitri Tymoczko & Jason Yust (2019), *Fourier Phase and Pitch-Class Sum*, MCM 2019, pp. 46–58 (§3, L221–291):**
  - Given an $n$-note chord $X$ scaled so octave $O = n$ (reduced octave $O/n = 1$, matching $4$ semitones in $12$-TET for $n=3$) with inter-onset gaps $d = (d_1, \dots, d_n) \ge 0$, $\sum_{j=1}^n d_j = n$, its zero-sum strongly-crossing-free (SCF) transpositional glide path in $n$-th Fourier space is
    $$Z_d(t) = \sum_{j=1}^n e^{2\pi i \alpha_j(t)}, \qquad \alpha_j(0) = \sum_{m=1}^{j-1} d_m, \quad \alpha_j(t) = \alpha_j(0) + t(d_j - 1).$$
  - Tymoczko & Yust left open (`p. 7 L281–291`): *"As of this writing, we cannot specify precisely how uneven a chord may become before the equivalence breaks down... Establishing precise bounds on the correspondence between the two spaces is thus a project for future work."*

## Formal Symbol Mapping (`scratch/FourierVoiceLeadingBound.lean`)
1. `halfplane_sum_ne_zero`:
   - `vs : List (Int × Int)` represents unit complex chord vectors $e^{2\pi i \alpha_j(t)}$ (scaled to integer grid); `a * v.1 + b * v.2 > 0` formalizes Tymoczko & Yust's open half-plane criterion, concluding `sumVec vs ≠ (0, 0)` for ALL chord sizes $n \ge 1$.
2. `three_equal_norm_sum_zero_iff`:
   - Characterizes exact nodal zeros $Z_d(t) = 0$ for $n = 3$ unit vectors of equal norm squared $R^2$: sum equals $0$ iff every pairwise inner product equals $-R^2/2$ ($\pm 120^\circ$ equilateral separation), producing exact reduced-octave nodal equations $\alpha_2 - \alpha_1 \equiv \alpha_3 - \alpha_2 \equiv \pm 1/3 \pmod 1$.
3. `gamma12_sharp_bound` & `gamma3_strict_bound`:
   - Under denominator clearing $t = p/q \in [0, 1]$ ($D = 3p^2 - 3pq + q^2 > 0$), formalizes the exact parametric nodal branches $\Gamma_1$ (`u*=1/3, v*=4/3`), $\Gamma_2$ (`u*=2/3, v*=5/3`), and $\Gamma_3$ (`u*=1/3, v*=7/3`) and proves $\|d - (1,1,1)\|_2^2 \ge \frac{2}{3}$ across ALL three nodal curves, with equality ONLY at `(1/3, 4/3, 4/3)` (`18`-TET `(2,8,8)`) and `(2/3, 2/3, 5/3)` (`18`-TET `(4,4,10)`).
4. `radius_improvement_and_nonmonotonicity`:
   - Certifies `(2/3) / (3/8) = 16/9 > 1` (exact $+77.8\%$ sharp improvement over the half-plane Euclidean unevenness bound `L2^2 = 3/8`) and `9/8 > 19/18` (`12`-TET `(0,1,5)` stays $w = 0$ with higher unevenness than $18$-TET `(0,16/3,6)` which winds $|w| = 1$).
