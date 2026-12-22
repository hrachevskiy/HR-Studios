import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as W
D=np.load('D.npy'); cut=D.mean((1,2))>14; f=np.minimum(D,3.).mean((1,2)); n=len(f)+1
lm=W(np.pad(np.where(cut,0,f),5,mode='edge'),11).max(1)
key=[0]
for j in range(len(f)):
    if cut[j] or (f[j]>.45*lm[j] and f[j]>.10): key.append(j+1)
k=np.array(key); g=np.diff(np.append(k,n)); ic=np.r_[True,cut[k[1:]-1]]
# refinement frames right after a real change, only where the clip is really slow
drop=np.zeros(len(k),bool)
for i in range(1,len(k)-1):
    if g[i-1]==1 and not ic[i] and np.median(g[max(0,i-5):i+6][g[max(0,i-5):i+6]>1] if (g[max(0,i-5):i+6]>1).any() else [1])>=4: drop[i]=1
k=k[~drop]; ic=ic[~drop]; g=np.diff(np.append(k,n)); sh=np.cumsum(ic)
a=k.astype(float).copy()
for i in range(len(k)):
    w=[j for j in range(max(0,i-6),min(len(k),i+7)) if sh[j]==sh[i]]
    # keep only neighbours with a similar rhythm
    lo=i
    while lo-1 in w and g[lo-1]<=2.2*np.median(g[w]) and g[lo-1]<=30: lo-=1
    hi=i
    while hi+1 in w and g[hi]<=2.2*np.median(g[w]): hi+=1
    lo=max(lo,i-min(i-lo,hi-i)); hi=min(hi,i+(i-lo))
    if hi>lo: x=np.arange(lo,hi+1); p=np.polyfit(x-i,k[lo:hi+1],1); a[i]=p[1]
a=np.maximum.accumulate(a+np.arange(len(a))*1e-6)
mg=np.array([g[[j for j in range(max(0,i-6),min(len(k),i+7)) if sh[j]==sh[i]]].mean() for i in range(len(k))])
np.savez('keys2.npz',k=k,g=g,a=a,sh=sh,mg=mg,n=n); print(len(k)); 
for s in range(0,220,10): q=(k>=s*30)&(k<s*30+300); print(s,round(float(mg[q].mean()),2),end=' | ')
q=(k>=27*30)&(k<28*30); print('\n',k[q]-810,np.round(a[q]-810,1))
