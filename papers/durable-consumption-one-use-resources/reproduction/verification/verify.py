from collections import deque


def transitions(state):
    consumed, grants, operations = state
    for worker in range(2):
        token = grants[worker]
        if token >= 0:
            updated = list(grants)
            updated[worker] = -1
            yield ((consumed, tuple(updated), (*operations, token)), "operation")
        else:
            for candidate in range(2):
                if not (consumed >> candidate) & 1:
                    updated = list(grants)
                    updated[worker] = candidate
                    yield ((consumed | (1 << candidate), tuple(updated), operations), "consume")
    yield ((consumed, (-1, -1), operations), "crash")


def valid(state):
    consumed, grants, operations = state
    active = [token for token in grants if token >= 0]
    authorised = (*active, *operations)
    return (all(consumed & (1 << token) for token in authorised)
            and len(set(authorised)) == len(authorised))


start = (0, (-1, -1), ())
pending = deque([start])
seen = {start}
edges = 0
while pending:
    state = pending.popleft()
    if not valid(state):
        raise RuntimeError("reachable state violates resource safety")
    for target, action in transitions(state):
        if state[0] & target[0] != state[0]:
            raise RuntimeError("durable record lost")
        if action != "operation" and target[2] != state[2]:
            raise RuntimeError("unexpected operation")
        edges += 1
        if target not in seen:
            seen.add(target)
            pending.append(target)
# Synthetic negative control: after one completed operation, erase only its
# durable history, then consume and attempt to start the same resource again.
restored = (0, (-1, -1), (0,))
after_conflicting_consume = (1, (0, -1), (0,))
if valid(restored) or valid(after_conflicting_consume):
    raise RuntimeError("unsafe recovery accepted")
print(f"ONE_USE_RESOURCE_PASS states={len(seen)} edges={edges} negative=2")
