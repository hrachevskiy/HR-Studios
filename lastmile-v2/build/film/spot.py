import json,re,base64,numpy as np,io
from PIL import Image
s=open('assets/js/yvn-data.js').read();Y=json.loads(s[s.index('{'):].rstrip().rstrip(';'))
B=np.frombuffer(base64.b64decode(Y['B']),dtype=np.int16)
im=np.array(Image.open(io.BytesIO(base64.b64decode(Y['DEM'].split(',')[1]))).convert('RGB')).astype(float);H=(im[...,0]*256+im[...,1])/32+700
n=H.shape[0];ext=Y.get('DEMext') or 8192
def te(x,z):
    u=(x+ext)/(2*ext)*(n-1);v=(z+ext)/(2*ext)*(n-1);i=np.clip(u.astype(int),0,n-2);j=np.clip(v.astype(int),0,n-2);a=u-i;b=v-j
    return (H[j,i]*(1-a)+H[j,i+1]*a)*(1-b)+(H[j+1,i]*(1-a)+H[j+1,i+1]*a)*b
P=[];d=0
while d<len(B):
    c=int(B[d]);h=float(B[d+2])/10;d+=6;pts=B[d:d+2*c].reshape(-1,2);d+=2*c
    if c<3: continue
    m=pts.mean(0)
    if abs(m[0])<2500 and abs(m[1]+300)<2600:P.append((pts.astype(float),h))
print(len(P),n,ext)
E=[];hh=[]
for p,h in P:
    q=np.roll(p,-1,0)
    for a,b in zip(p,q):
        L=np.hypot(*(b-a));k=max(1,int(L/4))
        for t in range(k):E.append(a+(b-a)*t/k);hh.append(h)
E=np.array(E);hh=np.array(hh)
city=json.loads((lambda s:s[s.index('{'):].rstrip().rstrip(';'))(open('assets/js/city-data.js').read()))
Rd=[]
for r in city['r']+(Y.get('SR') or []):
    p=np.array(r[1:]).reshape(-1,2)
    for a,b in zip(p[:-1],p[1:]):
        L=np.hypot(*(b-a));k=max(1,int(L/6))
        if abs(a[0])<2600 and abs(a[1]+300)<2700:
            for t in range(k):Rd.append(a+(b-a)*t/k)
Rd=np.array(Rd);T=np.frombuffer(base64.b64decode(Y['T']),dtype=np.int16).reshape(-1,3)[:,:2].astype(float)
from scipy.spatial import cKDTree as K
kb,kr,kt=K(E),K(Rd),K(T);eh=te(E[:,0],E[:,1])+hh
nx=np.array([-.94,-.342]);br=np.radians(199);A=np.array([np.sin(br),-np.cos(br)])
g=np.array([(x,z) for x in range(-1300,1300,12) for z in range(-2300,900,12)],float)
db=kb.query(g)[0];dr=kr.query(g)[0];front=g+nx*22;dbf=kb.query(front)[0];drf=kr.query(front)[0]
ok=np.where((db>16)&(db<70)&(dbf>17)&(dr>20))[0];out=[]
for i in ok:
    p=g[i];cx=p[0]+np.array([0,14,-14,0,0]);cz=p[1]+np.array([0,0,0,14,-14]);hs=te(cx,cz);sl=hs.max()-hs.min()
    if sl>1.6: continue
    cam=p+np.array([np.sin(np.radians(335)),-np.cos(np.radians(335))])*32;ch=te(cam[:1],cam[1:])[0]+7
    if kb.query(cam)[0]<9: continue
    v=E-cam;al=v@A;pe=np.abs(v@np.array([-A[1],A[0]]));m=(al>25)&(pe<al*.16);ang=np.degrees(np.arctan2((eh[m]-ch),al[m])).max() if m.any() else -9
    out.append((ang,-hs[0],p[0],p[1],db[i],sl,dr[i],drf[i],len(kt.query_ball_point(p,25))))
out=[o for o in out if np.hypot(o[2]-50,o[3]+700)<1150 and o[0]<3.2];out.sort(key=lambda o:o[0]+o[6]*.01+o[4]*.01);print(len(out))
for o in out[:25]:print([round(float(x),1) for x in o])
