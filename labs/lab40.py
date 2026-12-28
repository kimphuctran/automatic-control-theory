"""A common digital test for PI, fuzzy feedback, sliding control and tube MPC.
Simulation only. State measured exactly. Commands have a fixed 0.04 grid.
"""
from pathlib import Path
import os
import numpy as np
from scipy.optimize import minimize, LinearConstraint
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
vi=os.environ.get('BOOK_LANG')=='vi'
def tr(a,b):return b if vi else a
A,K,W,step=1.2,.8,.04,.04
def quant(v):
    return float(step*np.rint(np.clip(v,-.8,.8)/step))

def nominal(z,N=5):
    idx=np.arange(1,N+1)
    F=A**idx
    T=np.tril(A**(idx[:,None]-idx[None,:]))
    P=(1+.2*K*K)/(1-(A-K)**2)
    Q=np.diag([1.]*(N-1)+[P])
    H=T.T@Q@T+.2*np.eye(N)
    g=T.T@Q@(F*z)
    bnd=np.r_[np.full(N-1,.9),.7]
    s=minimize(lambda v:v@H@v+2*g@v, np.zeros(N), jac=lambda v:2*H@v+2*g,
               bounds=[(-.7,.7)]*N,constraints=LinearConstraint(T,-bnd-F*z,bnd-F*z),
               method='SLSQP',options={'ftol':1e-12})
    if not s.success:raise RuntimeError(s.message)
    assert np.max(abs(F*z+T@s.x)-bnd)<1e-7
    return s.x[0]

def simulate(mode,disturbance,x0=.9):
    I=0.;z=x=x0;rows=[]
    for w in disturbance:
        if mode==0:v=-.8*x+I
        elif mode==1:
            m=min(1.,abs(x)/.6)
            v=-((1-m)*.55+m*.85)*x
        elif mode==2:v=-.6*x-.1*np.clip(x/.12,-1,1)
        elif mode==3:
            u0=nominal(z)
            v=u0-K*(x-z)
        else:raise ValueError("Unknown controller")
        u=quant(v)
        rows.append([x,u,v,z])
        if mode==0:I+=-.12*x+.5*(u-v)
        if mode==3:
            assert abs(x-z)<=.1+1e-7 and abs(v)<=.8+1e-7
            z=A*z+u0
        x=A*x+u+w
        if mode==3:
            assert abs(x-z)<=.1+1e-7 and abs(x)<=1+1e-7
        if mode in (1,2):assert abs(x)<=1+1e-7
    return np.array(rows)
def main():
    w=np.r_[np.zeros(12),np.full(16,.04),np.tile([.04,-.04],16)]
    cases=['PI',tr('Fuzzy','Mờ'),tr('Sliding','Trượt'),'Tube MPC']
    f,axes=plt.subplots(2,1,figsize=(7.1,4.55),sharex=True,layout='constrained')
    for j,(label,c) in enumerate(zip(cases,('#9e4023','#005981','#705393','#00735b'))):
        x,u,v,z=simulate(j,w).T
        print(j,'sum x^2, sum u^2, TV with initial zero',
              np.round([x@x,u@u,np.sum(abs(np.diff(np.r_[0.,u])))],6))
        for ax,s in zip(axes,[x,u]):
            ax.step(range(len(s)),s,where='post',color=c,label=label,lw=1.2)
            ax.grid(alpha=.18)
        if j==3:
            axes[0].fill_between(range(len(z)),z-.1,z+.1,color=c,alpha=.12,step='post')
    axes[0].set_ylabel(tr('State','Trạng thái'))
    axes[0].legend(ncol=4,frameon=False,fontsize=8)
    axes[1].set(xlabel=tr('Sample','Chỉ số mẫu'),ylabel=tr('Command','Lệnh'))
    for b in (-.9,.9):
        for d in (-W,W):
            simulate(3,np.full(18,d),b)
    out=Path('figures');out.mkdir(exist_ok=True)
    f.savefig(out/'lab40.pdf');plt.close(f)
if __name__=='__main__':main()
