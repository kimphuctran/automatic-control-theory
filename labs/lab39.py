"""Ch. 39. Explicit and implicit sampled relays, a boundary layer and a Lyapunov check."""
from pathlib import Path
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def tr(a,b):
    return b if os.getenv('BOOK_LANG')=='vi' else a

def response(h, mode, d, s0=.173, K=1., phi=.05):
    if h<=0 or K<=0 or phi<=0:
        raise ValueError("Check positive scales")
    s=np.empty(len(d)+1)
    s[0]=s0
    w=np.empty(len(d))
    for k,load in enumerate(d):
        if mode=='relay':
            w[k]=-K*np.sign(s[k])
        elif mode=='layer':
            w[k]=-K*np.clip(s[k]/phi,-1,1)
        elif mode=='implicit':
            w[k]=-np.clip(s[k]/h,-K,K)
        else:
            raise ValueError('Unknown mode')
        s[k+1]=s[k]+h*(w[k]+load)
    return s,w

def main():
    K,D,h,phi=1.,.3,.02,.05
    # Alternating extremal disturbances are not required for the theorem.
    d=np.full(80,D)
    t=h*np.arange(len(d)+1)
    print('mode, max |s| from 0.6 s, total variation through 1.6 s')
    fig,(a,b)=plt.subplots(1,2,figsize=(8.8,3.55),layout='constrained')
    data=[('relay',tr('Relay','Rơle'),'#af4724',h*(K+D)),
          ('layer',tr('Layer','Lớp biên'),'#314a72',phi*D/K),
          ('implicit',tr('Implicit','Luật ẩn'),'#006c77',h*D)]
    for mode,label,col,bound in data:
        s,w=response(h,mode,d)
        tail=abs(s[t>=.6]).max()
        print(f'{mode:9s} {tail:.7f} {sum(abs(np.diff(w))):.5f}')
        if mode=='layer':
            assert np.isclose(s[-1],bound)
        else:
            assert tail<=bound+1e-12
        a.plot(t,s,'.-',c=col,lw=1,ms=3.7,label=label)
        b.step(t[:-1],w,where='post',c=col,lw=1.35,label=label)
    # Check every corner of the possible successor interval on a dense test grid.
    for mode,_,_,rad in data:
        z=np.linspace(-rad,rad,1001)
        if mode=='relay':
            w=-K*np.sign(z)
        elif mode=='layer':
            w=-K*np.clip(z/phi,-1,1)
        else:
            w=-np.clip(z/h,-K,K)
        assert np.max(abs(z+h*w))+h*D<=rad+1e-12
    z,_=response(h,'relay',np.zeros(6),s0=.007)
    assert np.allclose(z[::2],.007) and np.allclose(z[1::2],-.013)
    # Endpoints of the affine matrix inequality for continuous super-twisting.
    P=np.array([[3.,-1],[-1,1]])
    for mu in [-.5,.5]:
        A=np.array([[-1.,.5],[-2.+mu,0.]])
        Q=-(A.T@P+P@A)
        print('mu, eigenvalues of Q:',mu,np.linalg.eigvalsh(Q))
        assert np.linalg.eigvalsh(Q).min()>=2-np.sqrt(2)-1e-12
    # Stage coefficient check. The held controller acts on a second-order plant.
    H=.01
    F=1-np.exp(-H)
    G=(2*H-F)/2
    rho=np.exp(-H)-(1-np.exp(-H))*F/(2*G)
    assert abs(rho)<1 and G>0
    print('F, G, effective load bound, internal pole:',F,G,.6*G/H,rho)
    a.axhspan(-h*(K+D),h*(K+D),alpha=.12,color='#af4724')
    a.set(xlim=(.12,.66),ylim=(-.034,.112),ylabel=r'$s$ (m/s)')
    b.set(xlim=(.2,.74),ylim=(-1.2,1.79),
          ylabel=tr('Acceleration command','Lệnh gia tốc')+r' (m/s$^2$)')
    for ax in (a,b):
        ax.grid(alpha=.18)
        ax.set_xlabel(tr('Time (s)','Thời gian (s)'))
        ax.legend(fontsize=8,frameon=False,loc='upper right',ncol=1 if ax==a else 3)
    out=Path('figures')
    out.mkdir(exist_ok=True)
    fig.savefig(out/'lab39.pdf',bbox_inches='tight')
    plt.close(fig)

if __name__=='__main__':
    main()
