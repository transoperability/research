#!/usr/bin/env python3
"""Finite state exploration of the nonce allocator model in the note."""
from collections import deque
from dataclasses import dataclass

SENDER_LIMIT = 1 << 32
COUNTER_LIMIT = 1 << 64


@dataclass(frozen=True)
class State:
    high: int = 0
    next: int = 0
    limit: int = 0
    used: frozenset = frozenset()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def valid(state, cap):
    return (
        0 <= state.next <= state.limit <= state.high <= cap
        and all(
            0 <= n < state.high and (n < state.next or state.limit <= n)
            for n in state.used
        )
    )


def grant(state, length, cap):
    require(0 < length <= cap - state.high, "counter grant would exceed capacity")
    end = state.high + length
    return State(end, state.high, end, state.used)


def issue(state):
    require(state.next < state.limit, "no committed nonce available")
    n = state.next
    require(n not in state.used, "repeated nonce")
    return n, State(state.high, n + 1, state.limit, state.used | {n})


def crash(state):
    return State(state.high, state.high, state.high, state.used)


def encode(sender, counter):
    require(0 <= sender < SENDER_LIMIT, "sender out of range")
    require(0 <= counter < COUNTER_LIMIT, "counter out of range")
    return sender.to_bytes(4, "big") + counter.to_bytes(8, "big")


def explore(cap):
    initial = State()
    queue = deque([initial])
    seen = {initial}
    edges = issues = 0
    while queue:
        state = queue.popleft()
        require(valid(state, cap), "state invariant")
        transitions = [crash(state)]
        for n in range(1, cap - state.high + 1):
            transitions.append(grant(state, n, cap))
        if state.next < state.limit:
            n, successor = issue(state)
            require(n < cap, "issued counter beyond capacity")
            transitions.append(successor)
            issues += 1
        for next_state in transitions:
            edges += 1
            require(valid(next_state, cap), "transition invariant")
            if next_state not in seen:
                seen.add(next_state)
                queue.append(next_state)
    return len(seen), edges, issues


def must_reject(operation):
    try:
        operation()
    except RuntimeError:
        return
    raise RuntimeError("invalid operation was accepted")


def main():
    runs = [explore(cap) for cap in range(1, 8)]
    count, edges, sends = (sum(metric) for metric in zip(*runs))

    cases = [(s, n) for s in (0, 1, SENDER_LIMIT - 1) for n in (0, 1, COUNTER_LIMIT - 1)]
    require(len({encode(s, n) for s, n in cases}) == len(cases), "encoding collision")
    for s, n in cases:
        packed = encode(s, n)
        require(len(packed) == 12, "wrong nonce length")
        require(int.from_bytes(packed[:4], "big") == s, "sender round-trip")
        require(int.from_bytes(packed[4:], "big") == n, "counter round-trip")

    almost_full = State(COUNTER_LIMIT-1, COUNTER_LIMIT-1, COUNTER_LIMIT-1)
    final = grant(almost_full, 1, COUNTER_LIMIT)
    n, full = issue(final)
    require(n == COUNTER_LIMIT - 1 and valid(full, COUNTER_LIMIT), "final nonce rejected")
    must_reject(lambda: grant(full, 1, COUNTER_LIMIT))
    must_reject(lambda: issue(crash(final)))
    must_reject(lambda: encode(0, COUNTER_LIMIT))
    require(not valid(State(0, 0, 1), 4), "uncommitted lease accepted")
    require(not valid(State(0, 0, 0, frozenset({0})), 4), "stale high-water accepted")
    require(not valid(State(2, 0, 1, frozenset({0})), 4), "active lease overlaps history")

    print(f"NONCE_RESERVATION_REPLAY_PASS states={count} transitions={edges} issues={sends} controls=6")


if __name__ == "__main__":
    main()
