import numpy as np,onnxruntime as ort
from scipy.io import wavfile
sr,x=wavfile.read("a.wav"); x=(x.astype(np.float32)/32768).T; n=x.shape[1]
NF,HOP,DF,DT=6144,1024,3072,256; CH=HOP*(DT-1); trim=NF//2; gen=CH-2*trim
o=ort.SessionOptions(); o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; o.intra_op_num_threads=2; s=ort.InferenceSession('m.onnx',o,providers=['CPUExecutionProvider']); i0=s.get_inputs()[0]; print(i0.shape)
w=np.hanning(NF+1)[:-1].astype(np.float32)
def stft(a):
    a=np.pad(a,((0,0),(NF//2,NF//2)),mode='reflect'); fr=np.stack([a[:,k*HOP:k*HOP+NF]*w for k in range(DT)],2); f=np.fft.rfft(fr,axis=1) # ch,freq,t
    return np.concatenate([np.stack([f[c].real,f[c].imag]) for c in range(2)])[:,:DF].astype(np.float32)
def istft(S):
    S=np.pad(S,((0,0),(0,NF//2+1-DF),(0,0))); out=np.zeros((2,CH+NF),np.float32); nrm=np.zeros(CH+NF,np.float32)
    f=np.stack([S[0]+1j*S[1],S[2]+1j*S[3]]); fr=np.fft.irfft(f,axis=1)
    for k in range(DT): out[:,k*HOP:k*HOP+NF]+=fr[:,:,k]*w; nrm[k*HOP:k*HOP+NF]+=w*w
    return (out/np.maximum(nrm,1e-8))[:,NF//2:-NF//2]
step=int(gen*.75); pad=np.pad(x,((0,0),(trim+gen,trim+gen+CH))); O=np.zeros_like(pad); N=np.zeros(pad.shape[1],np.float32); win=np.hanning(CH+2)[1:-1].astype(np.float32)
for p in range(0,pad.shape[1]-CH,step):
    y=istft(s.run(None,{i0.name:stft(pad[:,p:p+CH])[None]})[0][0]); O[:,p:p+CH]+=y*win; N[p:p+CH]+=win; print(p//44100,flush=True)
inst=(O/np.maximum(N,1e-6))[:,trim+gen:trim+gen+n]*1.022; voc=x-inst
wavfile.write("inst.wav",sr,inst.T.astype(np.float32)); wavfile.write("voc.wav",sr,voc.T.astype(np.float32))
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print('mix',r(x),'inst',r(inst),'voc',r(voc))
for t in range(0,n//sr,10): print(t,round(r(inst[:,t*sr:(t+10)*sr]),1),round(r(voc[:,t*sr:(t+10)*sr]),1),end=' | ')
