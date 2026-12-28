"""Ch. 38. Reaching, sliding and sample-and-hold control of a positioning stage."""
import os
from pathlib import Path
import numpy as np
from scipy.linalg import expm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def tr(a,b):
    return b if os.getenv('BOOK_LANG') == 'vi' else a

m, c, lam, K = 2., 2., 2., 1.
load, e0, speed0 = .6, .175, 0.
eta = K-load/m
s0 = lam*e0 + speed0
hit = s0/eta
ehit = e0*np.exp(-lam*hit) + s0/lam*(1-np.exp(-lam*hit)) - eta*(hit/lam-(1-np.exp(-lam*hit))/lam**2)

def ideal(t):
    t = np.asarray(t, dtype=float)
    a = np.minimum(t,hit)
    s = np.maximum(0.,s0-eta*a)
    e = s/lam + eta/lam**2*(1-np.exp(-lam*a))
    e *= np.exp(-lam*(t-a))
    v = s-lam*e
    force = (c-m*lam)*v - np.where(t<hit,m*K,load)
    return e,v,force

def sampled(h=.01,limit=3.5,duration=2.):
    if h<=0 or limit<=0 or duration<h:
        raise ValueError('Check period, force limit and duration')
    t = h*np.arange(1+round(duration/h))
    x = np.empty((len(t),2))
    x[0] = [e0,speed0]
    u = np.empty(len(t)-1)
    g = c/m
    a = np.exp(-g*h)
    phi = (1-a)/g
    A = np.array([[1.,phi],[0.,a]])
    B = np.array([(h-phi)/c,(1-a)/c])
    aug = np.array([[0,1,0],[0,-g,1/m],[0,0,0.]])
    assert np.allclose(expm(h*aug)[:2],np.column_stack([A,B]))
    for k in range(len(t)-1):
        e,v = x[k]
        command = (c-m*lam)*v - m*K*np.sign(v+lam*e)
        u[k] = np.clip(command,-limit,limit)
        x[k+1] = A@x[k]+B*(u[k]+load)
    return t,x[:,0],x[:,1],u

def main():
    assert np.isclose(hit,.5)
    assert np.isclose(ideal(hit)[0],ehit)
    assert np.isclose(ehit,.175*(1-np.exp(-1)))
    print('hit time (s), error (m), speed (m/s):',hit,ehit,-lam*ehit)
    print('time to 1 mm (s):',hit+np.log(ehit/.001)/lam)
    for h in (.02,.01,.005):
        t,e,v,u = sampled(h)
        s = v+lam*e
        assert np.max(abs(u))<3.5
        after = t>=.6
        print(f'h={h}: max |s| after 0.6 s={abs(s[after]).max():.6f}, '
              f'TV={sum(abs(np.diff(u))):.2f} N')
    _,ee,vv,_=sampled(.01,.5)
    assert vv[1]+lam*ee[1]>s0
    t,e,v,u=sampled()
    tau=np.linspace(0,2,2001)
    eI,vI,uI=ideal(tau)
    assert np.max(abs(vI[tau>=hit]+lam*eI[tau>=hit]))<1e-10
    fig,(a,b)=plt.subplots(1,2,figsize=(8.6,3.55),layout='constrained')
    col,red='#006c77','#af4724'
    a.plot(1000*eI,vI,c=col,lw=2.3,label=tr('Ideal motion','Chuyển động lý tưởng'))
    a.plot(1000*e,v,c=red,lw=1,alpha=.85,label=tr('10 ms hold','Giữ lệnh 10 ms'))
    a.plot([0,125],[0,-.25],'--',color='#435569',label=r'$s=0$')
    a.scatter([1000*ehit],[-lam*ehit],s=28,c='black',zorder=4)
    a.annotate('0.50 s',(1000*ehit,-lam*ehit),xytext=(124,-.194),
               arrowprops=dict(arrowstyle='->'),fontsize=9)
    a.set(xlabel=tr('Position error (mm)','Sai lệch vị trí (mm)'),
          ylabel=tr('Speed with sign (m/s)','Vận tốc (m/s)'),ylim=(-.255,.02))
    b.plot(tau,uI,c=col,lw=2.3,label=tr('Ideal command','Lệnh lý tưởng'),zorder=3)
    b.step(t[:-1],u,where='post',c=red,lw=1.2,label=tr('Held force','Lực giữ từng chu kỳ'))
    b.set(xlim=(.45,.67),ylim=(-2.2,3.9),xlabel=tr('Time (s)','Thời gian (s)'),
          ylabel=tr('Force (N)','Lực (N)'))
    for ax in (a,b):
        ax.grid(alpha=.18)
        ax.legend(loc='upper left',fontsize=8,frameon=False)
    out=Path('figures')
    out.mkdir(exist_ok=True)
    fig.savefig(out/'lab38.pdf',bbox_inches='tight')
    plt.close(fig)

if __name__=='__main__':
    main()
