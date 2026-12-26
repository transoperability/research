"""Direct Toeplitz check (no polynomial algebra): for (n,m) and annihilator W, seeds s in F2^L with <s,w>=0 for w in W,
T_s[i][j] = s[i+n-1-j] (m x n). Uniform iff for every x != 0 the outputs T_s x over all permitted s hit each of 2^m values equally."""
import sys
def check(n, m, W):
    L = n + m - 1
    seeds = [s for s in range(1 << L) if all(bin(s & w).count('1') % 2 == 0 for w in W)]
    if len(seeds) != 1 << max(n, m):
        raise ValueError('seed count %d, expected 2^max(n,m)' % len(seeds))
    for x in range(1, 1 << n):
        cnt = {}
        for s in seeds:
            y = 0
            for i in range(m):
                b = 0
                for j in range(n):
                    if x >> j & 1: b ^= s >> (i + n - 1 - j) & 1
                y |= b << i
            cnt[y] = cnt.get(y, 0) + 1
        if len(cnt) != 1 << m or len(set(cnt.values())) != 1: return False
    return True
cases = [(3, 4, [0b10011, 0b100001]), (4, 3, [0b10011, 0b100001]),   # non-recurrence: z^4+z+1, z^5+1
         (3, 4, [0b10011, 0b100110])]                                   # recurrence control: f, z f
for n, m, W in cases:
    print(f"n={n} m={m} W={[bin(w) for w in W]} uniform={check(n, m, W)}")
# negative control: a W containing a product must fail
print("negative control (contains (z+1)(z^3+z+1)=z^4+z^3+z^2+1):", check(3, 4, [0b11101, 0b100001]))
