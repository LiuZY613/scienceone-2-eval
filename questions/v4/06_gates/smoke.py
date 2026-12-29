import numpy as np
from engine import solve
p=solve(dict(a=[2]*3,b=[1]*3,H=[[3,2,5]],lo=[2],hi=[5]))
assert p['logmass']==0
np.testing.assert_allclose(p['mean'],np.ones(3)/3)
np.testing.assert_allclose(p['cov'],(3*np.eye(3)-1)/36)
print("ok")

