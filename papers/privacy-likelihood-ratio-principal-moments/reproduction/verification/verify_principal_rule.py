"""Independent Hermite residual and cubature checks using fractions."""

from fractions import Fraction as F


def require(condition, label):
    if not condition:
        raise ValueError(label)


prob=[F(x,1000) for x in (4,6,986,3,1)]
pure=[F(x) for x in ('1/4','1/2','1','2','4')]
for index,support in enumerate((pure,[F(9,10)+x/10 for x in pure])):
    a,b=support[0],support[-1]
    moments=[sum(p*x**k for p,x in zip(prob,support)) for k in range(6)]
    m0,m1,m2,m3,_,m5=moments
    require(m0==m1==1,('normalization',index))
    mass=sum(p*(x-a)*(b-x) for p,x in zip(prob,support))
    u=sum(p*x*(x-a)*(b-x) for p,x in zip(prob,support))/mass
    nodes=(a,u,b)
    weights=[]
    for i,x in enumerate(nodes):
        other=[v for j,v in enumerate(nodes) if j!=i]
        y,z=other
        weights.append(sum(p*(t-y)*(t-z)/((x-y)*(x-z)) for p,t in zip(prob,support)))
    require(min(weights)>=0 and a<u<b,('weights',index))
    require(all(sum(w*x**k for w,x in zip(weights,nodes))==moments[k] for k in range(4)),
            ('moment matching',index))
    def hermite_bound(pivot):
        return sum(p*(x**5-(x-a)*(x-b)*(x-pivot)**2*(x+a+b+2*pivot))
                   for p,x in zip(prob,support))
    optimal=hermite_bound(u)
    fixed=hermite_bound(F(1))
    require(optimal==sum(w*x**5 for w,x in zip(weights,nodes)),('Hermite equality',index))
    require(m5<optimal<fixed<b*b*m3,('bound ordering',index))
    if index:
        require(fixed==F('1.0019021644140625') and b*b*m3==F('1.690845105625'),('mixture values',index))
    else:
        require((fixed-optimal)/fixed==F(5646956,61751756869),('relative decrease',index))
print('VERIFIED_PRINCIPAL_RULE_AND_HERMITE')
