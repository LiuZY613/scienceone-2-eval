import numpy as np
from engine import solve
f = dict(d=1.,A0=np.array([[-.5]]),U=np.zeros((1,1)),H=np.zeros((1,1)),
         G=np.zeros((1,1)),D=np.zeros((1,1)),R=np.eye(1),y=np.array([0.]))
x=solve(np.ones(1),np.eye(1),[f],0.)
assert abs(x["mean"][-1,0]-np.exp(-.5))<1e-10
assert abs(x["ll"]+.5*np.log(2*np.pi))<1e-10
print("public check ok")
