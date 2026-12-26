from itertools import product

D_BITS = 3
C_BITS = 4
D_MAX = 1 << D_BITS
C_MAX = 1 << C_BITS


def encode(device, counter):
    if not (0 <= device < D_MAX and 0 <= counter < C_MAX):
        raise ValueError("field out of range")
    return (device << C_BITS) | counter


def reserve(high_water, count):
    if count <= 0 or high_water + count > C_MAX:
        raise ValueError("invalid lease or counter exhausted")
    return range(high_water, high_water + count), high_water + count


def require_disjoint(ranges):
    counters = set()
    for interval in ranges:
        for counter in interval:
            if counter in counters:
                raise ValueError("overlapping leases")
            counters.add(counter)


all_pairs = list(product(range(D_MAX), range(C_MAX)))
if len({encode(*pair) for pair in all_pairs}) != len(all_pairs):
    raise SystemExit("encoding is not injective")
schedules = 0
for width in range(1, 5):
    repeats = C_MAX // width
    for stop in range(1, repeats + 1):
        high_water = 0
        ranges = []
        for _ in range(stop):
            interval, high_water = reserve(high_water, width)
            ranges.append(interval)
        require_disjoint(ranges)
        for crash_after in range(width + 1):
            emitted = [c for interval in ranges[:-1] for c in interval]
            emitted.extend(ranges[-1][:crash_after])
            if high_water < C_MAX:
                resumed, _ = reserve(high_water, 1)
                emitted.extend(resumed)
            else:
                try:
                    reserve(high_water, 1)
                except ValueError:
                    pass
                else:
                    raise SystemExit("counter did not stop at exhaustion")
            if len(emitted) != len({encode(0, counter) for counter in emitted}):
                raise SystemExit("counter reused after restart")
            schedules += 1
try:
    require_disjoint([range(1, 5), range(4, 7)])
except ValueError:
    pass
else:
    raise SystemExit("overlap control was accepted")
print(f"IV_ALLOCATION_PASS pairs={len(all_pairs)} schedules={schedules} overlap_rejected=1")
