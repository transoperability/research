#!/usr/bin/env python3
"""verify_gamma_witness — γ(J(n,4)) 상한 증인 독립 검사기.

증인 JSON만 읽어 정의로 직접 검사한다. 생성기 코드를 쓰지 않는다(비트마스크 탐욕 재현 없음).
검사: ① 블록은 n개 원소의 4-부분집합인가 ② 모든 4-부분집합 T가 어떤 블록 F와 |T∩F|>=3을 갖는가.
출력: JOHNSON_JN4_GAMMA_PASS <n=..,k=..> / FAIL 사유.

사용: python3 verify_gamma_witness.py <witness_dir>
"""
import itertools, json, sys
from pathlib import Path


def check(path):
    d = json.loads(Path(path).read_text())
    n, k, W = int(d["n"]), int(d["k"]), [tuple(x) for x in d["witness"]]
    assert len(W) == k, f"블록 수 {len(W)} != 선언 k={k}"
    for F in W:
        assert len(set(F)) == 4 and min(F) >= 0 and max(F) < n, f"블록이 4-부분집합이 아님: {F}"
    total = 0
    uncovered = []
    for T in itertools.combinations(range(n), 4):
        total += 1
        if not any(len(set(T) & set(F)) >= 3 for F in W):
            uncovered.append(T)
            if len(uncovered) > 20:
                break
    if uncovered:
        return False, f"미커버 {len(uncovered)}+ / 총 {total}: {uncovered[:3]}"
    return True, f"n={n} k={k} cv={total} 전수 커버"


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "witnesses")
    files = sorted(p for p in root.glob("gamma_jn4_n*.json"))
    if not files:
        print("FAIL 증인 파일 없음")
        return 1
    bad = 0
    for p in files:
        ok, msg = check(p)
        print(("  " if ok else "X ") + p.name + " · " + msg)
        bad += 0 if ok else 1
    print("FAIL" if bad else "JOHNSON_JN4_GAMMA_PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
