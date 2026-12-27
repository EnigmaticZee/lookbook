"""Makes the three looping walks in the homepage's Storybook block. Free. python3 looks/site/story_loops.py
They walk toward us, so each clip is steadied on them (they keep one size), then joined to itself on the most alike moment."""
import subprocess, sys; from pathlib import Path; import cv2, numpy as np
H = Path(__file__).resolve().parent; CL = H.parent / 'storybook/clips'; TMP = Path(sys.argv[1]) if len(sys.argv) > 1 else None
def blend(A, B, z):
    """slides one frame into the other along the way things moved, so nothing doubles"""
    g = lambda f: cv2.GaussianBlur(cv2.cvtColor(f.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.2); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); a, b = g(A), g(B); f, r = D.calc(a, b, None), D.calc(b, a, None)
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); w = lambda im, fl, k: cv2.remap(im, x + fl[..., 0] * float(k), y + fl[..., 1] * float(k), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return w(A, r, z) * (1 - z) + w(B, f, 1 - z) * z
for o, out in (('A', 'rich'), ('C', 'pick'), ('D', 'cheap')):
    c = cv2.VideoCapture(str(CL / f'{o}_walk.mp4')); F = []
    while (r := c.read())[0]: F.append(r[1])
    n = len(F); G = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in F]; h, w = G[0].shape; M = [np.eye(3)]; box = np.array([[380, 480], [640, 480], [640, 850], [380, 850]], np.float32)   # the father's robe
    for i in range(1, n):
        b = cv2.perspectiveTransform(box[None], M[-1])[0]; m = np.zeros_like(G[0]); cv2.fillPoly(m, [b.astype(np.int32)], 255)
        p = cv2.goodFeaturesToTrack(G[i-1], 400, .003, 4, mask=m); q, st, _ = cv2.calcOpticalFlowPyrLK(G[i-1], G[i], p, None, winSize=(25, 25)); ok = st.ravel() == 1
        A, _ = cv2.estimateAffinePartial2D(p[ok], q[ok], ransacReprojThreshold=1.5); M.append(np.vstack([A, [0, 0, 1]]) @ M[-1])
    t = np.arange(n); s = np.array([np.hypot(m[0, 0], m[1, 0]) for m in M]); ctr = np.array([(m @ [510, 660, 1])[:2] for m in M]); s = np.exp(np.polyval(np.polyfit(t, np.log(s), 2), t)); cx, cy = (np.polyval(np.polyfit(t, ctr[:, k], 2), t) for k in (0, 1))
    k = s.max() / s; S = []
    for i in range(n):
        x0 = np.clip(cx[i] - cx[-1] / k[i], 0, w - w / k[i]); y0 = np.clip(cy[i] - cy[-1] / k[i], 0, h - h / k[i]); S.append(cv2.warpAffine(F[i], np.float32([[k[i], 0, -x0 * k[i]], [0, k[i], -y0 * k[i]]]), (w, h), flags=cv2.INTER_CUBIC).astype(np.float32))
    g = [cv2.GaussianBlur(cv2.resize(f, (180, 320)), (0, 0), 1)[90:300, 25:165] for f in S]; X = 12
    best = min((np.mean([abs(g[a + j] - g[a + P + j]).mean() for j in range(X)]), P, a) for P in range(38, n - X) for a in range(0, n - P - X + 1)); d, P, a = best
    L = [S[a + i] if i >= X else blend(S[a + i + P], S[a + i], .5 - .5 * np.cos(np.pi * (i + 1) / (X + 1))) for i in range(P)]
    print(out, 'frames', n, 'grew %.2fx' % (s.max() / s[0]), 'loop', P, 'from', a, 'difference at the join %.1f' % d)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '25', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(H / f'a/story-{out}.mp4')], stdin=subprocess.PIPE)
    for f in L: ff.stdin.write(f.clip(0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); cv2.imwrite(str(H / f'a/story-{out}.jpg'), L[X].clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 82])
    if TMP: cv2.imwrite(str(TMP / f'sl_{out}.jpg'), np.hstack([cv2.resize(L[int(i) % P], (260, 462)) for i in (X, X + (P - X) // 2, P - 1, 2, 5, 8, 11)]))
