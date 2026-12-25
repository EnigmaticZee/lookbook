"""Free: gives the deeper v4 takes the tone color of Fox's old v3 recordings (average spectrum in bands, at most 7 dB)."""
import numpy as np, subprocess
from pathlib import Path
SR=44100; N=2048; O=Path('three/voice')
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def spec(ps):
    S=0
    for p in ps:
        x=load(p); F=np.lib.stride_tricks.sliding_window_view(x,N)[::1024]; e=(F**2).mean(1); F=F[e>e.max()*.02]; s=(np.abs(np.fft.rfft(F*np.hanning(N)))**2).mean(0); S=S+s/s.sum()
    return S
f=np.fft.rfftfreq(N,1/SR); C=np.geomspace(90,9000,16)
def bands(S): return np.array([10*np.log10(S[(f>=c/1.25)&(f<c*1.25)].mean()) for c in C])
L=('f6','f5','v4'); g=bands(spec([f'setA/voice/{l}__v3__t{t}.mp3' for l in L for t in (1,2)]))-bands(spec([O/f'{l}__deep__t{t}.mp3' for l in L for t in (1,2)]))
g=np.clip(np.convolve(np.pad(g-np.median(g),1,'edge'),[.25,.5,.25],'valid'),-7,7); g=np.where(C<220,np.maximum(g,-2.),g)   # never thin out his chest
print(dict(zip(C.astype(int).tolist(),g.round(1).tolist())))
G=10**(np.interp(np.log(np.maximum(f,20)),np.log(C),g)/20); h=np.roll(np.fft.irfft(G),N//2)*np.hanning(N)
for l in L:
    for t in (1,2):
        x=load(O/f'{l}__deep__t{t}.mp3'); y=np.convolve(x,h,'same').astype(np.float32); y*=.9/max(.9,np.abs(y).max())
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',str(O/f'{l}__deepshaped__t{t}.mp3')],input=y.tobytes(),check=True)
