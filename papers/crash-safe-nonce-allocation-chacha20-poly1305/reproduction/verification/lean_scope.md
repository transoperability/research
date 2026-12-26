# Lean verification scope

NonceReservation.lean contains eight audited theorems. They establish the
reachable-state invariant, freshness and capacity of issuance, and injectivity
of the sender/counter encoding. The model parameterizes capacity and assumes
atomic committed reservation, serialized issuance and restart from durable state.
The finite Python checker independently explores the same transition rules at
small capacities and tests boundary serialization.

The proof audit reports only standard Lean axioms: propositional extensionality,
quotient soundness and classical choice. No sorryAx occurs.
