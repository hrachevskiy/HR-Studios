import numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d,uniform_filter1d
sr,v=wavfile.read('voc.wav'); _,m=wavfile.read('inst.wav'); h=int(.02*sr)
e=np.sqrt((v.mean(1)[:len(v)//h*h].reshape(-1,h)**2).mean(1)); act=(e>10**(-38/20)).astype(np.float32)
act=maximum_filter1d(act,31); act=uniform_filter1d(act,25)   # stays down between the words, eases in and out
g=np.interp(np.arange(len(v))/h,np.arange(len(act))+.5,.44*(1-act)+.22*act)[:,None].astype(np.float32)
x=v+m*g; r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print('voice share',act.mean(),'music',r(m*g),'voice',r(v)); wavfile.write('mix.wav',sr,x.astype(np.float32))
