import cv2,numpy as np
P='/home/claude/promo/master.mp4'
c=cv2.VideoCapture(P);prev=None;D=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA).astype(np.int16)
    if prev is not None:
        d=np.abs(g-prev).max(2); b=d[:264].reshape(33,8,60,8).mean((1,3)); D.append(b.astype(np.float32))
    prev=g
np.save('D.npy',np.array(D))
