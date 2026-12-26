import sys
if len(sys.argv) != 1:
    sys.stderr.write("usage: python3 differences.py\n")
    sys.exit(2)
# Independent finite checks of Theorem 2 (R^{(n,eps)}) extension columns for j >= 5.
# For i <= 4, the common shift -20(j-4) cancels; for i >= 5, every vertical step is 20.
count = 0
for n in range(6, 101):
    for j in range(5, n):
        c = [100 * n - d - 20 * (j - 4) for d in [95, 90, 70, 50, 0]] + [100 * n - 20 * (j - i) for i in range(5, j)]
        steps = [b - a for a, b in zip(c, c[1:])]
        if (n, j) == (7, 6):
            print("n=7, j=6, i=1..5:", steps)
        if steps != [5, 20, 20, 50] + [20] * (j - 5):
            raise ArithmeticError((n, j, c))
        count += 1
print(count, "columns checked, n=6..100")
