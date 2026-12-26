"""Replay two directional likelihood-ratio profiles in rational arithmetic."""

from fractions import Fraction as F


def require(condition, case):
    if not condition:
        raise ValueError(case)


a, b = F(1,4), F(4)
law=((F(1,2),F(2,3)),(F(2),F(1,3)))
require(sum(w*x for x,w in law)==1,'likelihood-ratio normalization')
privacy,positive=0,0
for k in range(17):
    c=F(k,16)
    t=a+(b-a)*c
    forward=sum(w*max(x-t,0) for x,w in law)
    scaled=(b-a)*sum(w*max((x-a)/(b-a)-c,0) for x,w in law)
    require(forward==scaled,('affine transform',k))
    if t>=1:
        privacy+=1
        positive+=forward>0
    else:
        reverse=sum(w*max(1-x/t,0) for x,w in law)
        require(forward==1-t+t*reverse,('reverse threshold',k))
require((privacy,positive)==(13,4),'counts')
require(sum(w*max(x-1,0) for x,w in law)==F(1,3),'zero epsilon')
print('RELEASE_REPLAY_PASS')
