# TARGET_NOTE — MUSICA: Perfectly Balanced Sets of Order 3pq and p_1 p_2 p_3 (`arXiv:2611.05441v2`)

1. **원전 직접 확인 (`ORIGINALS_FIRST`, `TOT_PAPER_RELAY 0.1.9 §2.7`):**
   - 원저자: Paul Lascabettes, Sidney Ali, Alexandre Popoff, Moreno Andreatta, *"Construction, Enumeration and Duality of Perfectly Balanced Musical Sets of Order $2pq$"*, `arXiv:2611.05441v2` (`Main.tex`, `72,926` chars).
   - §3 Theorem `thm:cas2pq` (`A = P_1 Q_1 + \delta P_2 Q_2`), §4 Prop. `prop:highest_lowest_cardinalities` (`2pq` 최대 기수 `pq - p - q + 2`, `6p` 최대 `2p - 1`), §5 Theorem `thm:Pairwise_Association` (`A+B=C`), §5.2 DFT modulus proposition (`|\hat{A}(k)|=|\hat{B}(k)|` for $k \notin \{0, pq\}$).
   - §6 Conclusion (lines 747–754): `2pq`를 넘어선 일반 차수에서의 쌍대성 일반화 미결 제기 및 `Z_105`에서 기수 `(29, 37, 39)`를 갖는 세 NP-MPB 집합의 완전 삼중 타일링(Figure `fig:N105`) 제시.

2. **중복 점검 (`ATLAS/ATTACK_LOCKS/`):**
   - 기존 `MUSICA` 잠금 3건 (`fourier-voice-leading-bound`, `rhythm-integer-ratio-null`, `weak-tiling-pd-t2`) — `2611.05441` 및 `vanishing sums of roots of unity / perfectly balanced` 관련 작업 `0`건. 비중복 확인.

3. **공략 전략:**
   - 군환 잉여 $\mathbb{Z}[C_3]/(C_3)$에서 `3×3` rank-1 행렬 $M_{ij} \equiv R_i + S_j$와 coset-free 조건을 전수 분류하여 `180`개 정준 행렬 및 `24`개 완전 3-타일링 삼중항 도출 (`(29, 37, 39)` 재현 포함).
   - 임의 3-분할 $(X_0, X_1, X_2)$ of $C_{p_1}$ 리프팅으로 전 홀수 세 소수 곱 $p_1 p_2 p_3$ 3-타일링 존재성 및 $2pq$ 4-타일링 / $T_{\mathrm{MPB}}(6p)=4$ 확정.
   - 부동소수점 없이 원분다항식 $\Phi_d(X) \in \mathbb{Z}[X]$의 정확한 정수 다항식 나눗셈(`F-53`)만으로 DFT 위상 일치 $\widehat{B}(k) = \omega_3^{\pm 1}\widehat{A}(k)$, $\widehat{C}(k) = \omega_3^{\mp 1}\widehat{A}(k)$ 전수 인증.
