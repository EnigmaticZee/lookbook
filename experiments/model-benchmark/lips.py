"""Free check: does the mouth move when there is sound and rest when there is none? (movement in the mouth box, speech vs silence)"""
import cv2,numpy as np,subprocess,sys; from pathlib import Path
BOX={'fox':(.38,.17,.56,.31),'tariq':(.38,.29,.60,.40)}
def au(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for f in sorted([*Path('setA/talk').glob('*.mp4'),*Path('setB/talk').glob('*.mp4')]):
    n='fox' if 'fox' in f.stem else 'tariq'; x=au(f'refs/talk_{n}.wav'); v=cv2.VideoCapture(str(f)); fps=v.get(5); b=BOX[n]; G=[]
    while 1:
        ok,a=v.read()
        if not ok: break
        H,W=a.shape[:2]; G.append(cv2.resize(cv2.cvtColor(a[int(b[1]*H):int(b[3]*H),int(b[0]*W):int(b[2]*W)],6),(120,120),interpolation=3).astype(float))
    m=np.array([0]+[np.abs(G[i]-G[i-1]).mean() for i in range(1,len(G))]); e=np.array([np.sqrt((x[int(i/fps*24000):int((i+1)/fps*24000)]**2).mean()) if (i+1)/fps*24000<len(x) else 0 for i in range(len(G))])
    k=np.ones(3)/3; m,e=np.convolve(m,k,'same'),np.convolve(e,k,'same'); sp=e>.02
    best=max(((np.corrcoef(np.roll(m,-l)[8:-8],e[8:-8])[0,1],l) for l in range(-6,7)))
    print(f'{f.stem:32s} movement speech {m[sp].mean():5.2f} silence {m[~sp].mean():5.2f}  best match {best[0]:.2f} at {best[1]/fps*1000:+.0f} ms')
