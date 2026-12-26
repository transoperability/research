"""Enumerate spanning tree-universal hosts on four and five vertices."""
from itertools import combinations, permutations

def census(n, trees):
    edges=tuple(combinations(range(n),2))
    edge_bit={edge:1<<i for i,edge in enumerate(edges)}
    labels=list(permutations(range(n)))
    def image(edgeset, labeling):
        return sum(edge_bit[tuple(sorted((labeling[u],labeling[v])))] for u,v in edgeset)
    copies=[{image(tree,p) for p in labels} for tree in trees]
    counts={}
    for m in range(n-1,2*n-3):
        hosts=[]
        for choice in combinations(edges,m):
            mask=image(choice,tuple(range(n)))
            if all(any(mask & pattern==pattern for pattern in typ) for typ in copies):
                hosts.append(choice)
        if hosts:
            labels_by_class={min(image(host,p) for p in labels) for host in hosts}
            counts[m]=(len(hosts),len(labels_by_class))
        else:
            counts[m]=(0,0)
    return counts

data={4:[[(0,1),(0,2),(0,3)],[(0,1),(1,2),(2,3)]],5:[[(0,1),(0,2),(0,3),(0,4)],[(0,1),(1,2),(2,3),(3,4)],[(0,1),(0,2),(0,3),(3,4)]]}
expected={4:{3:(0,0),4:(12,1)},5:{4:(0,0),5:(0,0),6:(75,2)}}
for n,trees in data.items():
    observed=census(n,trees)
    if observed!=expected[n]:
        raise ValueError((n,observed))
    print(f"n={n}: edge count -> (labelled universal hosts, unlabelled classes): {observed}")
