"""Exact stationary return-kernel and wall-response certificates using fractions."""

from fractions import Fraction as F
from itertools import combinations


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def product(a,b):
    return [[dot(row,col) for col in zip(*b)] for row in a]


def subtract(a,b):
    return [[x-y for x,y in zip(row,col)] for row,col in zip(a,b)]


def unique_solution(matrix,rhs):
    """Solve an overdetermined rational system, returning None if not unique."""
    m = [list(map(F,row))+[F(value)] for row,value in zip(matrix,rhs)]
    n = len(matrix[0])
    next_row = 0
    for j in range(n):
        pivot = next((i for i in range(next_row,len(m)) if m[i][j]),None)
        if pivot is None:
            return None
        m[next_row],m[pivot]=m[pivot],m[next_row]
        scale=m[next_row][j]
        m[next_row]=[x/scale for x in m[next_row]]
        for i in range(len(m)):
            if i==next_row:
                continue
            scale=m[i][j]
            m[i]=[x-scale*y for x,y in zip(m[i],m[next_row])]
        next_row+=1
    if any(row[-1] for row in m[n:]):
        return None
    return [row[-1] for row in m[:n]]


def vertices(matrix,rhs):
    size=len(matrix[0])
    found=set()
    for k in range(1,size+1):
        for support in combinations(range(size),k):
            reduced=[[row[i] for i in support] for row in matrix]
            solution=unique_solution(reduced,rhs)
            if solution is None or min(solution)<0:
                continue
            point=[F(0)]*size
            for i,v in zip(support,solution):
                point[i]=v
            found.add(tuple(point))
    return sorted(found)


def check_returns():
    next_plus=[F(3,4),F(1,4),F(1,4),F(3,4)]
    plus=[1,1,0,0]
    minus=[1-x for x in plus]
    t=[F(1),F(1,2),F(1),F(3,2)]
    balance=[i-p for i,p in zip(plus,next_plus)]
    matrix=[balance,t,plus,minus]
    corners=vertices(matrix,[0,1,F(1,2),F(1,2)])
    assert len(corners)==2
    impulse=[4*s+2*d+2*(i-s/2) for s,d,i in zip(t,balance,plus)]
    altered=impulse.copy()
    altered[1]+=F(1,2)
    for label,local,expected in [('compensated',impulse,(F(4),F(4))),
                                 ('modified',altered,(F(4),F(17,4)))]:
        values=[dot(y,local) for y in corners]
        assert (min(values),max(values))==expected
        print(f"{label} wall: exact min {min(values)}, max {max(values)}")
    for corner in corners:
        assert dot(corner,t)==1 and dot(corner,plus)==dot(corner,minus)==F(1,2)
    print("both extreme walls have incoming orientation fluxes 1/2, 1/2")


def check_linked():
    mu=[F(1,2)]*2
    pi=[mu,mu]
    identity=[[1,0],[0,1]]
    baseline=[[-1,1],[1,-1]]
    perturb=[[-1,1],[0,0]]
    ref=subtract(pi,baseline)
    inverse=list(map(list,zip(*(unique_solution(ref,col) for col in zip(*identity)))))
    kernel=product(perturb,subtract(inverse,pi))
    baseline_force=[1,3]
    correction=[d+dot(row,baseline_force) for d,row in zip([0,-1],kernel)]
    test0=dot(mu,correction)
    test1=dot(mu,[dot(row,correction) for row in kernel])
    assert test0==0 and test1==F(-1,2)
    for x in (F(0),F(1,4),F(1,2),F(1)):
        stationary=[1/(2+x),(1+x)/(2+x)]
        direct=dot(stationary,[1,3-x])
        m=subtract(identity,[[x*v for v in row] for row in kernel])
        via_resolvent=2+x*dot(mu,unique_solution(m,correction))
        assert direct==via_resolvent==2-x*x/(2+x)
    print(f"linked-wall Taylor tests: first {test0}, next {test1}")
    print("four exact resolvent checks; p(1) = 5/3 at baseline p(0) = 2")


if __name__=="__main__":
    check_returns()
    check_linked()
