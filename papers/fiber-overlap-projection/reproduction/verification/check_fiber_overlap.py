from fractions import Fraction as Q
from itertools import product


def dot(left, right):
    return sum(a*b for a,b in zip(left,right,strict=True))


def main():
    cases = 0
    pmfs = [(Q(a, 4), Q(4-a, 4)) for a in range(5)]
    for pa, pb, la, lb, ra, rb in product(pmfs, repeat=6):
        direct = sum(pa[i]*pb[i]*x*y for i,(left,right) in enumerate(((la,ra),(lb,rb)))
                     for j,x in enumerate(left) for k,y in enumerate(right) if j == k)
        fibers = pa[0]*pb[0]*dot(la,ra) + pa[1]*pb[1]*dot(lb,rb)
        if direct != fibers or not 0 <= fibers <= dot(pa,pb):
            raise ValueError((pa,pb,la,lb,ra,rb))
        cases += 1
    # Equal outer marginals do not imply joint overlap.
    half, zero = Q(1, 2), Q(0)
    if dot((half,zero,zero,half),(zero,half,half,zero)) != 0:
        raise ValueError("disjoint witness")
    print(f"FIBER_OVERLAP_PASS cases={cases} disjoint=1")


if __name__ == "__main__":
    main()
