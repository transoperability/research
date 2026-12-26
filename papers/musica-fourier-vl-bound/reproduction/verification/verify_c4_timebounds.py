"""독자 재현 (2026-11-28 04:1x KST) — FOURIER_VL_BOUND C4 시간의존 하한.

정의는 묶음 자체 것: L2^2 = sum_j (d_j - 1)^2, sum_j d_j = n = 3,
alpha_j(t) = alpha_j(0) + t(d_j - 1), alpha_j(0) = sum_{m<j} d_m,
Z_d(t) = sum_j exp(2 pi i alpha_j(t))  (O/n = 1 정규화).

방법(작성자와 다른 경로): Z_d(t)=0 은 세 위상이 정확히 120도 간격이라는 것과 동치이므로
alpha_j(t) - theta = r_j (mod 1), {r_j} = {0,1/3,2/3} 의 6 순서 x 정수 shift 를 열거해
(d1,d2) 에 대한 2x2 선형계를 정확히 풀고, 실현 가능(d>=0, sum=3) 해 중 L2^2 최소를 취한다.
비교식: inf L2^2 = 2 / (3 (1 - 3t(1-t))).
"""
import itertools
import numpy as np

PERMS = ((0, 1/3, 2/3), (0, 2/3, 1/3), (1/3, 0, 2/3),
         (1/3, 2/3, 0), (2/3, 0, 1/3), (2/3, 1/3, 0))


def nodal_min(t, shift=4):
    best = None
    A = np.array([[1 - t, t], [1 - 2 * t, 1 - t]])
    det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
    if abs(det) < 1e-12:
        return None
    for r in PERMS:
        for n1, n2, n3 in itertools.product(range(-shift, shift + 1), repeat=3):
            b1 = (r[1] - r[0]) + (n2 - n1)
            b2 = (r[2] - r[0]) + (n3 - n1) - 3 * t
            d1, d2 = np.linalg.solve(A, np.array([b1, b2]))
            d3 = 3 - d1 - d2
            if d1 < -1e-9 or d2 < -1e-9 or d3 < -1e-9:
                continue
            l2 = (d1 - 1) ** 2 + (d2 - 1) ** 2 + (d3 - 1) ** 2
            if best is None or l2 < best[0]:
                best = (l2, (d1, d2, d3))
    return best


def main():
    worst = 0.0
    for t in (0.0, 0.1, 0.2, 0.25, 1/3, 0.4, 0.5, 2/3, 0.8, 0.9, 1.0):
        l2, d = nodal_min(t)
        pred = 2.0 / (3.0 * (1.0 - 3.0 * t * (1.0 - t)))
        worst = max(worst, abs(l2 - pred))
        print("t=%.4f d=(%.4f,%.4f,%.4f) L2^2=%.6f pred=%.6f" % (t, d[0], d[1], d[2], l2, pred))
    print("MAX_ABS_DIFF=%.2e" % worst)


if __name__ == "__main__":
    main()
