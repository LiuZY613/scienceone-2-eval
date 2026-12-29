"""Moment propagation for one exposure."""
import numpy as np

_cache = {}
def _exp(z):
    v, u = np.linalg.eig(z)
    return ((u * np.exp(v)) @ np.linalg.inv(u)).real

def local(frame, theta):
    d = frame["d"]
    a = frame["A0"] + theta * frame["U"]
    g, h = frame["G"], frame["H"]
    n = len(a)
    key = d, tuple(np.round(np.linalg.eigvals(a), 8)), h.shape
    if key in _cache:
        return _cache[key]
    f = _exp(a*d)
    avg = np.linalg.pinv(a*d) @ (f - np.eye(n))
    z = np.block([[a, g @ g.T], [np.zeros_like(a), -a.T]]) * d
    c = _exp(z)[:n, n:] @ f.T
    r = frame["R"] + frame["D"] @ frame["D"].T
    b = np.vstack([f, h @ avg])
    q = np.block([[c, c @ h.T / 2],
                  [h @ c / 2, r + h @ c @ h.T / 3]])
    _cache[key] = b, q
    return b, q
