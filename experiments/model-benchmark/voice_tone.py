"""Free: how deep and how full a voice take is. pitch = median Hz (lower is deeper), chest = energy 80-300 Hz against 300-3000 Hz in dB, air = energy above 4 kHz in dB."""
import subprocess, sys, numpy as np
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def tone(p):
    x=load(p); sr=16000; n=1024; F=[x[i:i+n] for i in range(0,len(x)-n,160)]; R=np.array([np.sqrt((f**2).mean()) for f in F]); f0=[]; S=0
    for f,r in zip(F,R):
        if r<R.max()*.12: continue
        g=(f-f.mean())*np.hanning(n); S=S+np.abs(np.fft.rfft(g))**2; a=np.fft.irfft(np.abs(np.fft.rfft(g,2*n))**2)[:n]; w=np.fft.irfft(np.abs(np.fft.rfft(np.hanning(n),2*n))**2)[:n]; a=a/a[0]/(w/w[0]+1e-3); lo,hi=sr//250,sr//60; seg=a[lo:hi]; m=seg.max()
        if m>.6: k=np.argmax(seg>m*.93); k+=int(np.argmax(seg[k:k+12])); f0.append(sr/(lo+k))
    fr=np.fft.rfftfreq(n,1/sr); b=lambda a,c:10*np.log10(S[(fr>=a)&(fr<c)].sum()); return dict(pitch=round(float(np.median(f0)),1),low=round(float(np.percentile(f0,10)),1),chest=round(b(80,300)-b(300,3000),1),air=round(b(4000,8000)-b(300,3000),1),secs=round(len(x)/sr,1))
if __name__=='__main__':
    for p in sys.argv[1:]: print(p.split('/')[-1].ljust(34),tone(p))
