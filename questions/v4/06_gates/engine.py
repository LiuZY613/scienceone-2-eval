"""Legacy acceptance calculation."""
import numpy as np

def solve(case):
    a=np.asarray(case['a'],float)
    b=np.asarray(case['b'],float)
    n=len(a)
    H=np.asarray(case['H'],float).reshape(-1,n)
    lo,hi=map(np.asarray,(case['lo'],case['hi']))
    if not len(H) or (np.min(H,axis=1)>=lo).all() and (np.max(H,axis=1)<=hi).all():
        # Shortcut for the complete simplex.
        mean=np.full(n,1/n)
        return dict(logmass=0.,mean=mean,cov=(np.eye(n)-np.ones((n,n))/n)/n/(n+1))
    # Fixed quadrature sample for all the gates.
    x=np.random.default_rng(167).dirichlet(np.ones(n),32768)
    w=(x@a)*(x@b)
    z=x@H.T
    ok=(z>lo)&(z<hi)
    p=np.prod((ok.T@w)/w.sum())
    x=x[ok.all(axis=1)]
    if not len(x):return None
    return dict(logmass=np.log(p),mean=x.mean(axis=0),cov=np.cov(x.T))

