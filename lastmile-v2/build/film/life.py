import json,base64,numpy as np,io,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
J=lambda f:(lambda s:json.loads(s[s.index('{'):].rstrip().rstrip(';')))(open(f).read())
Y=J('assets/js/yvn-data.js');C=J('assets/js/city-data.js');rng=np.random.default_rng(5)
R=4600;S=.5;N=int(2*R*S)            # 2 m cells
px=lambda p:np.round((np.asarray(p,float)+R)*S*16).astype(np.int32)
B=np.frombuffer(base64.b64decode(Y['B']),dtype=np.int16);bl=np.zeros((N,N),np.uint8);d=0
while d<len(B):
    c=int(B[d]);d+=6;p=B[d:d+2*c].reshape(-1,2);d+=2*c
    if c>2 and abs(p[:,0]).max()<R and abs(p[:,1]).max()<R: cv2.fillPoly(bl,[px(p)],255,cv2.LINE_8,4)
rd=np.zeros((N,N),np.uint8);W={0:26,1:16,2:10};roads=[]
for r in C['r']+(Y.get('SR') or []):
    p=np.array(r[1:],float).reshape(-1,2);k=r[0]%10;w=W.get(k,10 if r in C['r'] else 6)
    if len(p)<2 or abs(p).min(0).max()>R: continue
    roads.append((k,w,p,r[0]>=10));cv2.polylines(rd,[px(p)],False,255,max(1,int(round((w+1)*S))),cv2.LINE_8,4)
T=lambda k:np.array(Image.open(io.BytesIO(base64.b64decode(Y[k].split(',')[1]))).convert('RGB'))
def crop(a):
    n=a.shape[0];f=n/16384;i0=int((8192-R)*f);i1=int((8192+R)*f);return cv2.resize(a[i0:i1,i0:i1],(N,N),interpolation=cv2.INTER_LINEAR)
lc=crop(T('LC'));st=crop(T('ST'));print('lc',lc.reshape(-1,3).mean(0),'st',st.reshape(-1,3).mean(0))
street=(rd>0)|(st[...,0]>70);water=lc[...,2]>80
db=cv2.distanceTransform((bl==0).astype(np.uint8),cv2.DIST_L2,5)/S;ds=cv2.distanceTransform((~street).astype(np.uint8),cv2.DIST_L2,5)/S
at=lambda a,q:a[np.clip(((q[:,1]+R)*S).astype(int),0,N-1),np.clip(((q[:,0]+R)*S).astype(int),0,N-1)]
free=lambda q,b,s:(at(db,q)>b)&(at(ds,q)>s)&~at(water,q)&(np.abs(q)<R-20).all(1)
def along(sp,off,lim):
    o=[]
    for k,w,p,br in roads:
        if br: continue
        for a,b in zip(p[:-1],p[1:]):
            L=np.hypot(*(b-a))
            if L<sp: continue
            m=(a+b)/2
            if np.hypot(*m)>lim: continue
            u=(b-a)/L;n=np.array([-u[1],u[0]]);t=np.arange(sp/2,L,sp)+rng.uniform(-1,1);
            for sd in(-1,1):
                q=a+u*t[:,None]+n*sd*(w/2+off);o.append(np.c_[q,np.full(len(t),np.arctan2(u[0],u[1])+(np.pi if sd>0 else 0)),np.full(len(t),k)])
    return np.concatenate(o)
def thin(q,cell):
    k=np.floor(q[:,:2]/cell).astype(np.int64);_,i=np.unique(k[:,0]*100003+k[:,1],return_index=True);return q[np.sort(i)]
tr=along(10,3.2,4400);tr=tr[free(tr[:,:2],2.2,1.2)];tr=thin(tr,6);sz=rng.uniform(3.2,4.8,len(tr))+(tr[:,3]<2)*.8;A=np.c_[tr[:,:2],sz]
q=rng.uniform(-R+30,R-30,(900000,2));r=np.hypot(q[:,0],q[:,1]);q=q[(r<4400)&(rng.random(len(q))<np.clip(1.25-r/4400,.25,1))];q=q[free(q,3.2,2.5)]
pk=at(lc[...,0],q)>90;wd=at(lc[...,1],q)>90;keep=(pk&(rng.random(len(q))<.55))|wd|((at(db,q)<38)&(rng.random(len(q))<.42))|(rng.random(len(q))<.05);q=thin(q[keep],6.5);Bt=np.c_[q,rng.uniform(2.6,5.0,len(q))]
trees=thin(np.r_[A,Bt],4.6);print('trees',len(trees))
g=rng.uniform(-2700,2700,(420000,2));g=g[free(g,1.2,1.2)&(at(db,g)<26)|(free(g,1.5,1.5)&(at(lc[...,0],g)>90)&(rng.random(len(g))<.4))];g=g[free(g,1.2,1.2)];g=thin(g,5)[:60000];bush=np.c_[g,rng.uniform(.8,1.7,len(g))];print('bush',len(bush))
pc=along(6.4,-1.3,3300);pc=pc[(pc[:,3]>=1)&(rng.random(len(pc))<.42)&(at(db,pc[:,:2])>2)];pc=thin(pc,4.4);print('parked',len(pc))
um=along(7,4.6,1700);um=um[free(um[:,:2],1.6,.8)&(at(db,um[:,:2])<9)&(rng.random(len(um))<.30)];um=thin(um,4.5);print('umb',len(um))
b=lambda a:base64.b64encode(np.round(a).astype(np.int16).tobytes()).decode()
open('life.js','w').write('window.LM_LIFE='+json.dumps({'trees':b(np.c_[trees[:,:2]*7,trees[:,2]*100]),'bush':b(np.c_[bush[:,:2]*7,bush[:,2]*100]),'cars':b(np.c_[pc[:,:2]*7,pc[:,2]*1000]),'umb':b(np.c_[um[:,:2]*7,um[:,2]*1000])})+';')
import os;print(os.path.getsize('life.js')/1e6,'MB')
