"""Makes the three looping walks in the homepage's Night city block. Free. python3 looks/site/walk_loops.py
He walks toward us, so each clip is steadied on him (he keeps one size), then joined to itself on the same footstep."""
import subprocess, sys; from pathlib import Path; import cv2, numpy as np
H = Path(__file__).resolve().parent; CL = H.parent / 'night-city/clips'; TMP = Path(sys.argv[1]) if len(sys.argv) > 1 else None
for key, out in (('painted-animation', 'painted'), ('dark-deco', 'deco'), ('rotoscope', 'roto')):
    c = cv2.VideoCapture(str(CL / f'{key}_walk_1080p.mp4')); F = []
    while (r := c.read())[0]: F.append(r[1])
    n = len(F); G = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in F]; h, w = G[0].shape
    # how his upper body grows from frame to frame: chained similarity fits on points inside it
    M = [np.eye(3)]; box = np.array([[285, 520], [445, 520], [445, 800], [285, 800]], np.float32)
    for i in range(1, n):
        b = cv2.perspectiveTransform(box[None], M[-1])[0]; m = np.zeros_like(G[0]); cv2.fillPoly(m, [b.astype(np.int32)], 255)
        p = cv2.goodFeaturesToTrack(G[i-1], 300, .004, 4, mask=m); q, st, _ = cv2.calcOpticalFlowPyrLK(G[i-1], G[i], p, None, winSize=(25, 25)); ok = st.ravel() == 1
        A, _ = cv2.estimateAffinePartial2D(p[ok], q[ok], ransacReprojThreshold=1.5); M.append(np.vstack([A, [0, 0, 1]]) @ M[-1])
    s = np.array([np.hypot(m[0, 0], m[1, 0]) for m in M]); ctr = np.array([(m @ [365, 640, 1])[:2] for m in M]); t = np.arange(n)
    s = np.exp(np.polyval(np.polyfit(t, np.log(s), 2), t)); cx, cy = (np.polyval(np.polyfit(t, ctr[:, k], 2), t) for k in (0, 1))   # smooth, so his natural sway stays
    k = s.max() / s; ty = cy[-1]; S = []
    for i in range(n):   # same size, same place; never past the picture's edge
        x0 = np.clip(cx[i] - w / k[i] / 2, 0, w - w / k[i]); y0 = np.clip(cy[i] - ty / k[i], 0, h - h / k[i])
        S.append(cv2.warpAffine(F[i], np.float32([[k[i], 0, -x0 * k[i]], [0, k[i], -y0 * k[i]]]), (w, h), flags=cv2.INTER_CUBIC).astype(np.float32))
    # his step: how different his legs are at every gap; the slow drift of the street is taken out, so only the footsteps count
    g = [cv2.GaussianBlur(cv2.resize(f, (180, 320)), (0, 0), 1)[215:312, 66:114] for f in S]
    gap = np.arange(8, n - 11); d = np.array([np.mean([abs(g[i] - g[i + p]).mean() for i in range(n - p)]) for p in gap]); d -= np.polyval(np.polyfit(gap, d, 2), gap)
    cost = dict(zip(gap, d)); P = int(min((p for p in cost if p > 56), key=cost.get)); X = min(n - P, 16); S = S[n - P - X:]   # a short join, so nothing ghosts
    low = [int(p) for p in gap[1:-1] if cost[p] < cost[p-1] and cost[p] < cost[p+1] and cost[p] < -.4]
    L = [S[i] if i >= X else S[i] * (a := .5 - .5 * np.cos(np.pi * (i + 1) / (X + 1))) + S[i + P] * (1 - a) for i in range(P)]
    print(out, 'grew %.2fx' % (s.max() / s[0]), 'loop', P, 'frames, join', X, 'same step at', low, 'seam %.1f vs step %.1f' % (abs(L[-1] - L[0]).mean(), np.mean([abs(L[i] - L[i + 1]).mean() for i in range(P - 1)])))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '25', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(H / f'a/night-{out}.mp4')], stdin=subprocess.PIPE)
    for f in L: ff.stdin.write(f.clip(0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); cv2.imwrite(str(H / f'a/night-{out}.jpg'), L[0].clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 82])
    if TMP: cv2.imwrite(str(TMP / f'{out}.jpg'), np.hstack([cv2.resize(L[int(i) % P], (200, 356)) for i in [*np.linspace(X, P - 1, 5), P + 1, P + X // 2, P + X - 1]]))
