"""Exhaust the repaired fort subcase with no path vertices."""
for k in range(2, 9):
    c = list(range(4, 2*k+5))
    neighbors = [set() for _ in range(2*k+5)]
    edges = [(0,3),(1,3),(1,2),(0,c[0]),(0,c[2]),(2,c[0]),(2,c[2])]
    edges += list(zip(c,c[1:]+c[:1]))
    for u,v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    available = [2,3,*c]
    checked = 0
    for mask in range(1,1<<len(available)):
        fort = {v for i,v in enumerate(available) if mask&(1<<i)}
        if any(len(adj&fort)==1 for v,adj in enumerate(neighbors) if v not in fort):
            continue
        checked += 1
        if len(set(c)&fort)<k+1:
            raise SystemExit(f"Cycle density failure k={k} fort={sorted(fort)}")
    print(k,checked,"fort candidates meet the cycle bound")
