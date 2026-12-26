# V04 — 전수 트리집합 카운트 (h74_g10, 조기 break 제거)

Independent recheck · 2026-12-09 11:03 KST · 대상: 원고 prop:small(graph 10)

## 무엇을 했나

`h74_g10.py` 는 `fr.gar(T)["verdict"]=="GAR"` 를 만나면 `break` 로 combinations 루프를 빠져나간다. 그래서 확정 로그의 `exhaustive 19 {'tree': 61, 'GAR': 1}` 은 **전수 개수가 아니라 첫 GAR 까지 방문분**이다. 같은 검사기(`w37_angle.Frame.angle_tree`, `Frame.gar`)를 그대로 쓰고 조기 종료만 제거해 전수로 다시 셌다.

## 실측 (재생 267.8 s, `python -I -B -O`)

- `|TG| = 19` (graph 10 edges `(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,5),(2,4),(4,5)`, deg `[4,3,3,2,3,3]`)
- 정확 Kirchhoff `tau(L(G)) = 16368`
- `TREE_TOTAL 16368` — `angle_tree` 통과 8-부분집합 수는 `tau(L(G))` 와 **정확히 일치**(연결 술어 = 스패닝 트리 술어)
- `GAR_TOTAL 684` (비율 0.0418)
- 나머지 `15684` 개는 NOT_GAR (각 witness 존재) · UNDECIDED 0

## 결론

원고의 "61 중 1 GAR" 은 프로그램의 조기 종료를 세어 만든 수다. 옳은 문면: **16,368 트리집합 중 684 GAR**. 원고 prop:small 및 Check 를 이 수로 수리했다. 검수 CRITICAL 의 방향(61 이 틀림)은 맞고, 제시 하한 `≥144` 는 실값 대비 과소다.
