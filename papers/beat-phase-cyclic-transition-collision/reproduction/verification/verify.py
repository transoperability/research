from collections import Counter

P = (0, 1, 2, 3, 2, 1, 0, 3, 4, 3, 0, 2)
Q = (0, 3, 4, 3, 0, 1, 2, 3, 2, 1, 0, 2)
R = (57, 40, 30, 26, 36, 38, 44, 38, 36, 26, 30, 40)


def require(predicate, label):
    if not predicate:
        raise SystemExit(label)


def correlation(x):
    return tuple(sum(a * x[(i+h) % len(x)] for i,a in enumerate(x))
                 for h in range(len(x)))


def transition_layers(x, period):
    return [Counter((x[i], x[(i+1) % len(x)])
                    for i in range(r, len(x), period)) for r in range(period)]


def main():
    require(correlation(P) == R == correlation(Q), "Correlation witness")
    common, = transition_layers(P, 1)
    require(common == transition_layers(Q, 1)[0], "Transition multiset")
    require(len(common) == 12 and all(v == 1 for v in common.values()), "Distinct transitions")
    p3, q3 = transition_layers(P, 3), transition_layers(Q, 3)
    require(all(a != b for a,b in zip(p3,q3)), "All three coarse layers separate")
    require(p3[0][0,1] == 1 and q3[0][0,1] == 0, "Opening example")
    checks = 0
    for k in range(1, 7):
        x,y = P*k,Q*k
        require(correlation(x) == tuple(k * v for v in R) * k == correlation(y), "Correlation scale")
        for z in (x,y):
            require(transition_layers(z,1)[0] == Counter({t:k for t in common}), "Transition scale")
        for d in range(3,len(x)+1,3):
            if len(x) % d:
                continue
            for z,layers in ((x,p3),(y,q3)):
                finer = transition_layers(z,d)
                for r in range(3):
                    summed = sum(finer[r::3], Counter())
                    require(summed == Counter({edge:k*n for edge,n in layers[r].items()}), "Phase aggregation")
            require(transition_layers(x,d) != transition_layers(y,d), "Fine tensor separates")
            checks += 1
        for shift in range(3):
            shifted = x[-shift:] + x[:-shift]
            require(correlation(shifted) == correlation(x), "Shift-invariant correlation")
            require(transition_layers(shifted,3) == [transition_layers(x,3)[(r-shift)%3] for r in range(3)], "Shift of phases")
    require(transition_layers(P,1) == transition_layers(Q,1), "Collapsed tensor control")
    require(transition_layers(P,3) != transition_layers(P[1:]+P[:1],3), "Shift control")
    print(f"BEAT_PHASE_PASS comparison=1/1 phase_splits=3/3 finite_divisors={checks} negative_control=2/2")


if __name__ == "__main__":
    main()
