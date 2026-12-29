import numpy as np
from blocks import local

def _filter(m, P, frames, theta):
    means, covs, lag = [m.copy()], [P.copy()], []
    n, ll = len(m), 0.
    for item in frames:
        b, q = local(item, theta)
        ok = ~np.isnan(item["y"])
        if not np.any(ok):
            means.append(m)
            covs.append(P)
            lag.append(P)
            continue
        mask = np.r_[np.ones(n, bool), ok]
        t = b[mask]
        pred = t @ m
        cov = t @ P @ t.T + q[np.ix_(mask,mask)]
        residual = item["y"][ok] - pred[n:]
        r = cov[n:,n:]
        gain = cov[:n,n:] @ np.linalg.inv(r)
        ll -= .5*(len(ok)*np.log(2*np.pi)+np.linalg.slogdet(r)[1] +
                  residual @ np.linalg.solve(r, residual))
        lag.append(t[:n] @ P)
        m = pred[:n]+gain @ residual
        P = cov[:n,:n] - gain @ r @ gain.T
        means.append(m)
        covs.append(P)
    return dict(ll=ll, mean=np.array(means), cov=np.array(covs), lag=np.array(lag))

def solve(m, P, frames, theta):
    base = _filter(m, P, frames, theta)
    h = 1e-5
    lo, hi = [_filter(m, P, frames, theta+s*h)["ll"] for s in (-1, 1)]
    base["grad"] = (hi-lo)/(2*h)
    base["curvature"] = (lo - 2*base["ll"] + hi)/h**2
    return base
