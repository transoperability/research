# TARGET_NOTE — LEX: Constrained FEF1 Oracle Error Gap (`arXiv:2611.34488v1`)

1. **원전 직접 확인 (`ORIGINALS_FIRST`, `TOT_PAPER_RELAY 0.1.9 §2.7`):**
   - `2611.34488/arxiv.tex`: *Computing Constrained Fair Allocations* (`§2–§6`).
   - `Algorithm 1` (lines 198–230) & `Lemma~\ref{lem:candidate}` (line 250) & `Lemma~\ref{lem:ordinary}` (line 318) & `Theorem~\ref{thm:oracle}`: $\alpha = 1 - \delta$ 하나를 오라클 정확도와 욕구(desire) 판정에 동시에 사용하여 $u_i \ge \alpha^2 \mathrm{OPT}_i(U) \ge \beta v_i(Y)$에서 $\alpha^2 \approx 1 - 2\delta$ 제곱 손실이 발생하고, `eq:slack` (line 237)에서 $1 - 1/|Y|$를 $1 - 1/m$로 완화하여 $\delta \le 1/(2m)$ 제약을 받음.
   - `Theorem~\ref{thm:queries}` (lines 484–503): $m = 4r \approx 2(1+\xi)k$, $\alpha = 1 - c/m$ ($c > 2$)에서 $2^{\Omega(m)}$ 질의 하한.
   - `§6 Conclusion` (line 641): *"Theorems~\ref{thm:oracle} and~\ref{thm:queries} leave a constant-factor gap in the required error, between $1/(2m)$ and $2/m$."*

2. **중복 점검 (`ATLAS/ATTACK_LOCKS/`):**
   - 기존 `LEX` 잠금 3건 (`compact-af-signature-intersection`, `condorcet-dimension-4`, `efx-goods-4agents-m10`) — `2611.34488` 및 FEF1 오라클 오차 한계 관련 작업 `0`건. 비중복 확인.

3. **공략 전략:**
   - 욕구 문턱 파라미터 $\theta$와 오라클 정확도 $1-\delta$의 디커플링 + `D \in \mathcal{F}_i` 멤버십 단락(`|Y| \le m-1`)을 결합하여 $\delta \le 1/m$ (`(1-\varepsilon)/(m-1)`까지) 확장.
   - `m = 8` 1차원 배낭 빈 출발 반례를 정확 `Fraction` 실행기로 재현해 기존 Algorithm 1의 FEF1 실패 vs 분리형 Algorithm 1의 FEF1 성공을 분리.
   - `Theorem~\ref{thm:queries}`의 `2/m`이 왜 단순 상수 느슨함이 아니라 부분집합 비구분성 크기 합 보존 법칙($|M| \ge |A_1| + |Z|$)의 결과인지 규명하고, 잔여 다인원 구간 `(1/(m-1), 2/m]`은 `C3 OPEN`으로 분리.
