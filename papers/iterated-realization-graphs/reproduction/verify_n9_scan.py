from itertools import combinations as C, combinations_with_replacement as M


def graphic(d):
    d = sorted(d, reverse=True)
    while d and d[0]:
        k = d.pop(0)
        if k > len(d):
            return False
        for i in range(k):
            d[i] -= 1
        if min(d) < 0:
            return False
        d.sort(reverse=True)
    return True


def prime(d):
    n = len(d)
    return not any(
        0 < p + q < n and sum(d[:p]) == p * (n - q - 1) + sum(d[n - q :])
        for p in range(n)
        for q in range(n - p + 1)
    )


def realizations(d, limit):
    out = []

    def rec(r, i, E):
        if len(out) > limit:
            return
        if i == len(r):
            out.append(frozenset(E))
            return
        for S in C([j for j in range(i + 1, len(r)) if r[j]], r[i]):
            s = r[:]
            for j in S:
                s[j] -= 1
            rec(s, i + 1, E + [(i, j) for j in S])

    rec(list(d), 0, [])
    return out


def has_odd_hole(A):
    for L in range(5, len(A) + 1, 2):
        for S in C(range(len(A)), L):
            s = set(S)
            if all(len(A[v] & s) == 2 for v in S):
                seen = {S[0]}
                st = [S[0]]
                while st:
                    for u in A[st.pop()] & s:
                        if u not in seen:
                            seen.add(u)
                            st.append(u)
                if len(seen) == L:
                    return L
    return 0


def has_c5(A):
    return any(
        e not in A[b]
        and c not in A[a]
        and c not in A[e]
        and c > a
        and c != e
        and any(
            x > a and x != b and x not in A[a] and x not in A[b]
            for x in A[e] & A[c]
        )
        for a in range(len(A))
        for b, e in C(sorted(v for v in A[a] if v > a), 2)
        for c in A[b]
    )


prime_n = small = big = 0
free = []
for d in M(range(8, -1, -1), 9):
    if sum(d) % 2 or sum(d) > 36 or not graphic(d) or not prime(d):
        continue
    prime_n += 1
    R = realizations(d, 90)
    if len(R) > 90:
        big += 1
        continue
    if len(R) < 7:
        continue
    small += 1
    A = [
        {j for j in range(len(R)) if len(R[i] ^ R[j]) == 4}
        for i in range(len(R))
    ]
    if not has_c5(A):
        V = set(range(len(A)))
        co = [V - A[v] - {v} for v in V]
        free.append((d, len(A), has_odd_hole(A), has_odd_hole(co)))
print(prime_n, small, big, len(free))
for f in free:
    print(*f)
