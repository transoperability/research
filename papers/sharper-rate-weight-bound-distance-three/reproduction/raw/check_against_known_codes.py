# Independent check (stdlib only, read/print only): the new bound (6w+1)(n-k) >= 18n+1 against every
# known weight-optimal construction for d >= 3, n <= 12, in Wei-Han-He-Li-Liu, arXiv:2601.19848v2, Tables I-II.
# Upper value = a code that exists; the new bound must never exceed it.
T={(5,1):(4,4),(6,1):(4,4),(7,1):(4,4),(8,1):(4,4),(8,2):(4,4),(8,3):(6,6),(9,1):(4,4),(9,2):(4,4),(9,3):(5,5),
(10,1):(4,4),(10,2):(4,4),(10,3):(5,5),(10,4):(6,7),(11,1):(4,4),(11,2):(4,4),(11,3):(4,5),(11,4):(5,7),(11,5):(6,8),
(12,1):(4,4),(12,2):(4,4),(12,3):(4,5),(12,4):(5,7),(12,5):(6,8),(12,6):(8,10)}
D4={(10,1):(4,6),(10,2):(5,6),(11,1):(4,6),(11,2):(4,6),(12,1):(4,6),(12,2):(4,6),(12,3):(6,8),(12,4):(7,8)}
def least_w(n,k,a,b):
    w=4
    while (a*w+1)*(n-k)<b*n+1: w+=1
    return w
bad=0
for tab in (T,D4):
    for (n,k),(lo,up) in sorted(tab.items()):
        new,old=least_w(n,k,6,18),least_w(n,k,4,12)
        bad+=new>up
        print(n,k,'table',lo,up,'old',old,'new',new)
print('contradictions',bad)
print('first new exclusions: w=4 [[14,4]]:',least_w(14,4,6,18)>4,least_w(14,4,4,12)>4,' w=5 [[19,8]]:',least_w(19,8,6,18)>5,least_w(19,8,4,12)>5)
