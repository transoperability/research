"""Direct checks of the first example, entry identities and collision lifts."""

from itertools import accumulate


def triangular(index):
    return index * (index + 1) // 2


def sequence(limit):
    values = [0, 1]
    readback = [0] * (limit + 1)
    step = 1
    for n in range(1, limit + 1):
        if n > triangular(step):
            step += 1
        readback[n] = n - step
        if n < limit:
            values.append(2 * values[n] - values[readback[n]])
    return values, readback


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def check_example(values):
    seed = {values[13] - value for value in values[:13]}
    modified = seed - {2282, 2284} | {1999, 2567}
    sums = {0}
    for value in sorted(modified):
        sums |= {subtotal + value for subtotal in sums}
    require(len(modified & seed) == 11 and len(modified) == 13, "overlap")
    require(len(sums) == 8192 and max(modified) == 2567, "dimension 13")
    require(2 * values[13] - values[12] - values[11] == 2810, "height bound")


def check_entry(values, readback, max_offset):
    budgets = [values[n] - values[n - 1] - values[n - 2]
               for n in range(2, len(values))]
    require(all(a <= b for a, b in zip(budgets, budgets[1:])), "monotonicity")
    for m in range(1, max_offset + 1):
        start = triangular(m + 3)
        previous = triangular(m + 2)
        require(readback[start:start + 3] == [previous, previous, previous + 1],
                ("readback", m))
        bound = values[start] - 26
        require(budgets[start] <= bound < budgets[start + 1], ("entry", m))


def check_collisions(values, readback, max_offset, limit):
    prefix = [0, *accumulate(values)]
    jumps = [n for n in range(3, limit + 1) if readback[n] == readback[n - 1]]
    checked = 0
    for m in range(1, max_offset + 1):
        start = triangular(m + 3)
        terminal = 20 if m == 1 else triangular(m + 4) + 4
        a = {1, 4, 6, 7, 8, 10, 11, 12}
        b_head = {5, 9, 13}
        for j in range(2, m + 1):
            vertex = triangular(j + 3)
            a.update((vertex, vertex + 1))
            b_head.add(vertex + 2)
        require(max(a | b_head) < readback[terminal], ("base", m))
        for n in range(terminal, limit + 1):
            moved = {readback[j] for j in jumps if terminal <= j < n}
            tail = readback[n] + int(n in jumps)
            b = b_head | set(range(tail, n))
            indices = a | moved | b
            require(not ({0, 2} & indices) and max(indices) < n, ("range", m, n))
            require(not ((a | moved) & b) and len(b) - len(a | moved) == 1,
                    ("disjointness", m, n))
            difference = (sum(values[k] for k in b_head)
                          + prefix[n] - prefix[tail]
                          - sum(values[k] for k in a | moved) - values[n])
            require(difference == 2 * values[start] - 50, ("collision", m, n))
            checked += 1
    return checked


if __name__ == "__main__":
    u, p = sequence(500)
    check_example(u)
    check_entry(u, p, 25)
    checked = check_collisions(u, p, 25, 500)
    print("Dimension 13: all 8,192 subset sums are distinct")
    print("Entry: 25 offsets checked")
    print(f"Persistent collision witnesses: {checked:,} pairs checked")
