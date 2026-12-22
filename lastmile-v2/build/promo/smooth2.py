import cv2,numpy as np,subprocess,sys
cv2.setNumThreads(2)
P='/home/claude/promo/master.mp4'; t0,t1,out=int(float(sys.argv[1])*30),int(float(sys.argv[2])*30),sys.argv[3]
Z=np.load('keys2.npz'); k,g,a,sh,mg,n=[Z[x] for x in('k','g','a','sh','mg','n')]; n=int(n); H,Wd=1080,1920
c=cv2.VideoCapture(P); buf={}; pos=0
def F(i):
    global pos
    i=min(i,n-1)
    while pos<=i:
        ok,f=c.read(); 
        if pos>=t0-60: buf[pos]=f if ok else buf[pos-1]
        pos+=1
        for q in [q for q in buf if q<pos-44]: del buf[q]
    return buf[i]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','faster','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gx,gy=np.meshgrid(np.arange(Wd,dtype=np.float32),np.arange(H,dtype=np.float32)); K3=np.ones((3,3),np.uint8)
def flow(A,B):
    s=lambda x:cv2.cvtColor(cv2.resize(x,(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
    f=dis.calc(s(A),s(B),None); return cv2.GaussianBlur(f,(0,0),2.2)
up=lambda f:cv2.resize(f,(Wd,H),interpolation=cv2.INTER_LINEAR)*2
def warp(I,f,s): return cv2.remap(I,gx+f[...,0]*s,gy+f[...,1]*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
cache={}; cnt=0; big=0
def pair(i):
    if i in cache: return cache[i]
    cache.clear(); K0=F(int(k[i]+g[i]-1)).copy(); K1=F(int(min(k[i+1]+g[i+1]-1,k[i+1]+16))).copy(); f=flow(K0,K1); m=float(np.percentile(np.hypot(f[...,0],f[...,1]),97))*2
    if m>70: cache[i]=(K0,K1,None,None,None); return cache[i]
    b=flow(K1,K0); g0=cv2.cvtColor(K0,cv2.COLOR_BGR2GRAY); g1=cv2.cvtColor(K1,cv2.COLOR_BGR2GRAY); e=cv2.morphologyEx(g0,cv2.MORPH_GRADIENT,K3)
    st=((cv2.absdiff(g0,g1)<9)&(e>70)&(cv2.dilate(g0,K3)>120)).astype(np.uint8); st=cv2.morphologyEx(st,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); r=int(min(35,max(9,2*m+7)))|1
    st=cv2.GaussianBlur(cv2.dilate(st,np.ones((r,r),np.uint8))*255,(0,0),5); cache[i]=(K0,K1,up(f),up(b),cv2.merge([st]*3).astype(np.uint16) if st.any() else None); return cache[i]
small=lambda x:cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA)
i=0
for t in range(t0,t1):
    while i+1<len(k) and a[i+1]<=t: i+=1
    while i>0 and a[i]>t: i-=1
    h=int(np.searchsorted(k,t,side='right')-1)
    if sh[h]!=sh[i]: i=h   # never cross a cut
    ft=F(t); ok=i+1<len(k) and sh[i+1]==sh[i] and mg[i]>1.06 and a[i]<=t and a[i+1]-a[i]<=40
    if not ok: enc.stdin.write(ft.tobytes()); continue
    al=float(min(1.,max(0.,(t-a[i])/max(1e-3,a[i+1]-a[i])))); ft=ft.copy(); K0,K1,f,b,ST=pair(i)
    if f is None: big+=1; enc.stdin.write(ft.tobytes()); continue
    I=K0 if al<.03 else K1 if al>.97 else cv2.addWeighted(warp(K0,f,-al),1-al,warp(K1,b,-(1-al)),al,0)
    if ST is not None and .03<=al<=.97: L=cv2.addWeighted(K0,1-al,K1,al,0); I=((L*ST+I*(255-ST))//255).astype(np.uint8)
    if t!=k[h]+g[h]-1:
        m=(cv2.absdiff(small(ft),small(F(int(k[h]+g[h]-1)))).max(2)>9).astype(np.uint8)
        if 0<m.mean()<.35:
            m=cv2.dilate(m,np.ones((5,5),np.uint8)); m=cv2.resize(cv2.GaussianBlur(m*255,(0,0),1.5),(Wd,H)); M=cv2.merge([m]*3).astype(np.uint16); I=((ft*M+I*(255-M))//255).astype(np.uint8)
    enc.stdin.write(I.tobytes()); cnt+=1
enc.stdin.close(); enc.wait(); print('interpolated',cnt,'fast passthrough',big)
