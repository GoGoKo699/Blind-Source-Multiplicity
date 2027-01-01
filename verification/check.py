"""Direct diagonalization and permutation tests on Gaussian source triples."""
import numpy as np
from itertools import permutations,product
def shape(word):
    rows=[]
    for x in word:
        for row in rows:
            k=next((j for j,v in enumerate(row) if v>x),len(row))
            if k==len(row): row.append(x); break
            x,row[k]=row[k],x
        else: rows.append([x])
    return tuple(map(len,rows))
for h in (.2,.1,.05):
    x=np.array([-h,0,h])
    s=np.linalg.eigvalsh(np.exp(-(x[:,None]-x)**2/8)/3)[::-1]
    assert .15<s[1]/h**2<.18 and .006<s[2]/h**4<.008
    a=(1-np.sqrt(2*(s@s)-1))/2
    pair=[1-a,a,0.]
    assert abs(sum(t*t for t in pair)-s@s)<1e-13
    for b in (2,3,5):
        dist={}
        for w in product(range(3),repeat=b):
            v=shape(w)
            dist[v]=dist.get(v,0)+np.prod([s[i] for i in w])-np.prod([pair[i] for i in w])
        tv=sum(map(abs,dist.values()))/2
        if b==2: assert tv<1e-12
        if b==3: assert abs(dist[1,1,1]-np.prod(s))<1e-13
        if b==5: assert tv<30*s[1]*s[2]
print('Gram spectra, pair ambiguity and third-row detection passed.')
