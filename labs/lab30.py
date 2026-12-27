"""Ch. 30. The cost of acquiring a view and a protected comparison of two policies.
Data are synthetic. Counts denote independent episodes, not image frames.
"""
from pathlib import Path
import os
import numpy as np
from scipy.stats import beta, binom
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def tr(a,b):
    return b if os.environ.get('BOOK_LANG')=='vi' else a

def upper(k,n,alpha):
    if not (0 <= k <= n and n>0 and 0<alpha<1):
        raise ValueError('Check count, sample size and tail probability')
    if k==n:
        return 1.
    u = beta.ppf(1-alpha,k+1,n-k)
    assert np.isclose(binom.cdf(k,n,u),alpha,atol=1e-10)
    return u

def after(p, sensitivity=.9, false_positive=.1, stop=.1):
    positive = p*sensitivity+(1-p)*false_positive
    return (np.minimum(stop*positive,p*sensitivity)
            + np.minimum(stop*(1-positive),p*(1-sensitivity)))

def main():
    p=.12
    value=min(.1,p)-after(p)
    assert np.isclose(value,.0684)
    print("Bayes loss after observing, gross value, net value:",after(p),value,value-.04)
    # old right & new right, old wrong & new right, old right & new wrong, both wrong
    counts=np.array([[427,32,1,20],[88,8,6,18]])
    n=counts.sum(axis=1)
    hurt=counts[:,2]
    limits=np.array([upper(int(k),int(m),.025) for k,m in zip(hurt,n)])
    print("old and new errors:",counts[:,[1,3]].sum(),counts[:,[2,3]].sum())
    print("pooled U (separate iid-mixture design only):",upper(int(hurt.sum()),int(n.sum()),.05))
    print("stratum rates, simultaneous upper limits:",hurt/n,limits)
    assert limits[0]<.03<limits[1]
    min_n=int(np.ceil(np.log(.025)/np.log(.97)))
    assert upper(0,min_n,.025)<=.03<upper(0,min_n-1,.025)
    print("minimum zero-event sample size per stratum:",min_n)
    grid=np.linspace(0,1,1001)
    gross=np.minimum(.1,grid)-after(grid)
    assert gross.min()>=-1e-12
    fig,(a,b)=plt.subplots(1,2,figsize=(8.4,3.35),layout='constrained')
    a.plot(grid,gross,color='#006c77',lw=2,label=tr('Value of a view','Giá trị quan sát'))
    a.axhline(.04,color='#b34322',ls='--',label=tr('Exposure cost','Chi phí phơi nhiễm'))
    a.scatter([p],[value],color='#b34322',zorder=3)
    a.set(xlim=(0,1),ylim=(0,.09),xlabel=tr('Prior hazard probability','Xác suất có hiểm họa ban đầu'),ylabel=tr('Expected loss saved','Tổn thất kỳ vọng tránh được'))
    a.legend(frameon=False,fontsize=8)
    b.axhline(3,color='#b34322',ls='--',label=tr('Limit','Ngưỡng'))
    b.vlines([0,1],100*hurt/n,100*limits,color='#1d4058',lw=2)
    b.scatter([0,1],100*limits,marker='_',s=190,color='#1d4058',label=tr('Upper bound','Cận trên'))
    b.scatter([0,1],100*hurt/n,color='#006c77',s=38,label=tr('Observed','Tỷ lệ quan sát'))
    b.set(xlim=(-.55,1.38),ylim=(0,12),ylabel=tr('New errors per 100 episodes','Số lỗi mới trên 100 lượt'))
    b.set_xticks([0,1],[tr('Clear','Tầm nhìn rõ'),tr('Occluded','Bị che khuất')])
    b.legend(fontsize=8,frameon=False,loc='upper left')
    for ax in (a,b): ax.grid(axis='y',alpha=.18)
    out=Path('figures');out.mkdir(exist_ok=True)
    fig.savefig(out/'lab30.pdf',bbox_inches='tight')
    plt.close(fig)
if __name__=='__main__':
    main()
