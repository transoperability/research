# 한국 배달앱 '단건배달 vs 묶음배달' 2단 큐 임계(`δ* = 1/6 건/분`) 정리

- **출처:** 문제 제기: [arXiv:2109.14156v1 (WY)](https://arxiv.org/pdf/2109.14156) · 배치 대기 공식: [arXiv:2408.01047v2 Eq. (2) (SX)](https://arxiv.org/pdf/2408.01047)
- **성취 유형:** `B/C (단건 12분 vs 2건 묶음 18분에서 피크 1/2분 대기 vs 심야 10분 대기 역전 및 정확 교차 도착률 δ*=1/6 건/분 증명)`
- **검증기:** `verification/verify_meal_delivery_batching.py`
- **재생 명령:**
 1. `shasum -a 256 -c SHA256SUMS`
 2. `/usr/bin/python3 -I -B verification/verify_meal_delivery_batching.py`
- **성공 토큰 (1줄):** `MEAL_DELIVERY_BATCHING_PASS cap_gain=4/3 save_ord=3 w_peak=1/2 w_off=10 delta_star=1/6 invalid_input=3`

## 핵심 요약
- 이 원고의 모형에서 유도한 배치 대기 공식 $W_{\text{batch}}(n) = \frac{n-1}{2\delta}$와 단건(`12분`) 대비 2건 묶음(`18분`, 건당 `3분` 라이더 절약, 용량 `4/3`배)을 결합하면, 피크타임($\delta=1$건/분)에는 배치 대기가 **`1/2`분(`30초`)**에 불과해 묶음배달이 압도적으로 유리합니다.
- 반면 심야 저수요($\delta=1/20$건/분)에서는 배치 대기가 **`10`분**으로 치솟아 라이더 절약(`3`분)을 역전하며, 정확한 체제 전환 임계점이 **$\delta^* = 1/6$건/분 (`시간당 10건`)**임을 증명했습니다.
