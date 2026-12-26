# `Baumann §6.2` `n = 10` (`adm`-컴팩트 + $\mathrm{stb}=\emptyset$) 완전 사전 기록 증서 (`2026-12-04 17:41 KST`)

- **작성:** (v3.9` · `OPERATION BEYOND HORIZON`)
- **증거 등급:** **`[증서]`** (`7/7 kissat --plain + drat-trim s VERIFIED + 2/2 POSCTRL SAT` + `Init`-only Lean 4 `ResidualGate` / `C3FreeResidualGate`)
- **검증기:** `/COMPACT_AF_SEM_EXPEDITION/seal_n10_all_drat.py` (`/usr/bin/python3 -I -B -O`, `0 assert`, `0 float`)
- **실행 로그:** `/COMPACT_AF_SEM_EXPEDITION/runs/seal_n10_all_drat_node2_20261204.log` (`rc=0`, `17:28–17:41 KST`)

## 1. 논리적 완전성 구조
1. **Richardson 정리:** $\mathrm{stb}(F)=\emptyset$ 인 유한 AF $F$는 반드시 방향 홀수 순환을 포함한다.
2. **방향 $C_3$ 케이스 (`rev=0,1,2,3`):** 2-사이클 포함 모든 방향 $C_3$가 `ResidualGate.lean` (`adm_misses_three_of_no_stb`: `min_missed=3`) 하에서 `UNSAT + drat-trim s VERIFIED` (`4/4`).
3. **$C_3$-free 케이스 ($C_5, C_7, C_9$):** $C_3$-free (`240`개 3-절) + `/work/c3free-residual-gate-20261204/C3FreeResidualGate.lean` (`min_missed=4`) 하에서 `UNSAT + drat-trim s VERIFIED` (`3/3`).
4. **결론:** $n = 10$에서 $\mathrm{adm}$-컴팩트이면서 $\mathrm{stb}(F)=\emptyset$ 인 AF는 존재하지 않는다. 따라서 $\Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(10) \subseteq \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(10)$ 이며, 기존 $n_{\min}(\mathrm{sem}\neq\mathrm{stb}) \in [10, 15]$ 범위가 **`[11, 15]`** 로 축소되었다.

## 2. `7/7 DRAT s VERIFIED + 2/2 POSCTRL SAT` 실측표

| 구분 | 조건 | 결과 | 반복(stb 차단) | 변수 / 절 | DRAT 사전 기록(ms) | 총 시간(ms) |
|---|---|---|---|---|---|---|
| `POSCTRL #1` | `C_3 rev=1` (`ResidualGate` 해제) | `SAT rc=10` | - | - | - | `10` |
| `POSCTRL #2` | `C_5 + C_3-free` (`ResidualGate` 해제) | `SAT rc=10` | - | - | - | `10` |
| `C_3 rev=0` | `min_missed=3` | `UNSAT + s VERIFIED` | `48` (`220`) | `2,986 / 12,674` | `2,008` | `8,620` |
| `C_3 rev=1` | `min_missed=3` | `UNSAT + s VERIFIED` | `77` (`324`) | `3,547 / 15,193` | `19,003` | `42,130` |
| `C_3 rev=2` | `min_missed=3` | `UNSAT + s VERIFIED` | `91` (`385`) | `3,850 / 16,625` | `156,421` | `351,155` |
| `C_3 rev=3` | `min_missed=3` | `UNSAT + s VERIFIED` | `88` (`396`) | `3,926 / 16,826` | `153,599` | `372,074` |
| `C_5 C_3-free` | `min_missed=4` | `UNSAT + s VERIFIED` | `36` (`183`) | `2,879 / 12,441` | `3,826` | `9,699` |
| `C_7 C_3-free` | `min_missed=4` | `UNSAT + s VERIFIED` | `16` (`90`) | `2,378 / 10,105` | `807` | `1,973` |
| `C_9 C_3-free` | `min_missed=4` | `UNSAT + s VERIFIED` | `8` (`48`) | `2,131 / 8,890` | `247` | `660` |

