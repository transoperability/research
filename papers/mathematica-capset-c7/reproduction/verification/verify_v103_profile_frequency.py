#!/usr/bin/env python3
"""
Pure-integer/rational verification for Zenodo 24705589 (1.0.3):
  Proposition 4: Exact frequency lower bound nu >= 54 for profile (111, 110, 67)
  in any 288-point cap in AG(7,3), and nu >= 69 when (110, 110, 68) is absent.
Pure Python stdlib, pure-integer division-free, deterministic.
"""
from fractions import Fraction


def comb3(x):
    return divmod(x * (x - 1) * (x - 2), 6)[0]


def diagram_point(a, b, c):
    return (a * a + b * b + c * c, 2 * comb3(a) + 2 * comb3(b) + 2 * comb3(c))


def build_T():
    triples = []
    for a in range(289):
        if a > 112:
            continue
        for b in range(a + 1):
            c = 288 - a - b
            if c < 0 or c > b:
                continue
            if a == 112 and b == 112 and c > 34:
                continue
            if a + b >= 222 and c > 55:
                continue
            triples.append((a, b, c))
    return triples


def lower_hull(pts):
    pts_sorted = sorted(set(pts))
    hull = []
    for p in pts_sorted:
        while len(hull) >= 2:
            x1, y1 = hull[-2]
            x2, y2 = hull[-1]
            x3, y3 = p
            if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


def ceil_fraction(f):
    q, r = divmod(f.numerator, f.denominator)
    return q + 1 if r > 0 else q


def check_hull_frequency(triples, excluded, expected_e1, expected_e2, expected_nu_min):
    H0 = divmod(3**7 - 1, 2)[0]
    H1 = divmod(3**6 - 1, 2)[0]
    H2 = divmod(3**5 - 1, 2)[0]
    s = 288
    pcr_x = Fraction(s * H0 + s * (s - 1) * H1, H0)
    pcr_y = Fraction(s * (s - 1) * (s - 2) * H2, 3 * H0)

    pts = [diagram_point(*t) for t in triples if t not in excluded]
    lh = lower_hull(pts)

    edge_idx = None
    for i in range(len(lh) - 1):
        if lh[i][0] <= pcr_x <= lh[i + 1][0]:
            edge_idx = i
            break
    if edge_idx is None:
        raise RuntimeError("No supporting edge brackets Pcr_x")

    e1, e2 = lh[edge_idx], lh[edge_idx + 1]
    if e1 != expected_e1 or e2 != expected_e2:
        raise RuntimeError(f"Supporting edge mismatch: got {(e1, e2)}")

    slope = Fraction(e2[1] - e1[1], e2[0] - e1[0])
    # Verify every point in pts lies on or above the supporting line
    for px, py in pts:
        line_y = e1[1] + slope * (px - e1[0])
        if py < line_y:
            raise RuntimeError(f"Point {(px, py)} lies below supporting line")

    y_edge_pcr = e1[1] + slope * (pcr_x - e1[0])
    diff_pcr = pcr_y - y_edge_pcr
    if diff_pcr >= 0:
        raise RuntimeError("Expected negative ordinate deficit at Pcr")

    p111 = diagram_point(111, 110, 67)
    y_edge_111 = e1[1] + slope * (p111[0] - e1[0])
    diff_111 = p111[1] - y_edge_111
    if diff_111 >= 0:
        raise RuntimeError("Expected negative ordinate deficit at P(111,110,67)")

    nu_exact = (H0 * diff_pcr) * Fraction(1, 1)
    # exact division without / operator:
    nu_exact = Fraction(H0 * diff_pcr.numerator * diff_111.denominator,
                        diff_pcr.denominator * diff_111.numerator)
    nu_ceil = ceil_fraction(nu_exact)
    if nu_ceil != expected_nu_min:
        raise RuntimeError(f"Expected nu_min={expected_nu_min}, got {nu_ceil}")
    return diff_pcr, diff_111, nu_exact, nu_ceil


def main():
    triples = build_T()
    if len(triples) != 213:
        raise RuntimeError(f"Expected 213 triples in T, got {len(triples)}")

    p96 = diagram_point(96, 96, 96)
    p110 = diagram_point(110, 110, 68)
    p111_109 = diagram_point(111, 109, 68)

    dp1, d111_1, nu1, c1 = check_hull_frequency(
        triples,
        {(111, 110, 67), (112, 109, 67)},
        p96,
        p110,
        54,
    )
    print(f"[PROP4-GENERAL] diff_pcr={dp1} diff_111={d111_1} nu_exact={nu1} nu_min={c1}")

    dp2, d111_2, nu2, c2 = check_hull_frequency(
        triples,
        {(111, 110, 67), (112, 109, 67), (110, 110, 68)},
        p96,
        p111_109,
        69,
    )
    print(f"[PROP4-NO-110-110-68] diff_pcr={dp2} diff_111={d111_2} nu_exact={nu2} nu_min={c2}")

    # Negative control: if (112, 109, 67) is NOT excluded, (111, 110, 67) alone is not forced (>= 0)
    pts_with_112 = [diagram_point(*t) for t in triples if t != (111, 110, 67)]
    lh_with_112 = lower_hull(pts_with_112)
    H0 = divmod(3**7 - 1, 2)[0]
    H1 = divmod(3**6 - 1, 2)[0]
    H2 = divmod(3**5 - 1, 2)[0]
    pcr_x = Fraction(288 * H0 + 288 * 287 * H1, H0)
    pcr_y = Fraction(288 * 287 * 286 * H2, 3 * H0)
    neg_ok = False
    for i in range(len(lh_with_112) - 1):
        if lh_with_112[i][0] <= pcr_x <= lh_with_112[i + 1][0]:
            e1, e2 = lh_with_112[i], lh_with_112[i + 1]
            slope = Fraction(e2[1] - e1[1], e2[0] - e1[0])
            y_edge = e1[1] + slope * (pcr_x - e1[0])
            if pcr_y >= y_edge:
                neg_ok = True
                print(f"[NEGATIVE_CONTROL-KEEP-112] Pcr_y - edge_y = {pcr_y - y_edge} >= 0 (no forced (111,110,67))")
            break
    if not neg_ok:
        raise RuntimeError("Negative control failed")

    print("V103_PROFILE_FREQUENCY_VERIFIED triples=213 nu_min=54 nu_min_no110=69 negative_controls=1")


if __name__ == "__main__":
    main()
