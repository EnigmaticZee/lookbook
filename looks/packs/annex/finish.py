#!/usr/bin/env python3
"""The last step of this look: camera push, color, rain, glow and grain. Free, runs on your computer.

  python3 finish.py clip.mp4 finished.mp4 indoor       (or outdoor, or another finish listed in settings.json)
  python3 finish.py picture.png check.png outdoor      one frame, to check the color
Needs: pip install numpy opencv-python, and ffmpeg."""
import json, math, subprocess, sys
from pathlib import Path
import cv2, numpy as np
H = Path(__file__).resolve().parent; W, T = 1080, 1920; F = np.float32
def load_cube(p):
    L = [l.split() for l in Path(p).read_text().splitlines() if l and l[0] in '-0123456789']; n = round(len(L) ** (1 / 3)); return np.array(L, F).reshape(n, n, n, 3).transpose(2, 1, 0, 3)
def cube(a, L):
    n = L.shape[0] - 1; x = np.clip(a, 0, 1) * n; i = np.minimum(x.astype(np.int32), n - 1); f = x - i; o = np.zeros_like(a)
    for r in (0, 1):
        for g in (0, 1):
            for b in (0, 1): o += L[i[..., 0] + r, i[..., 1] + g, i[..., 2] + b] * ((f[..., 0] if r else 1 - f[..., 0]) * (f[..., 1] if g else 1 - f[..., 1]) * (f[..., 2] if b else 1 - f[..., 2]))[..., None]
    return o
LEVEL = {'day': (0, 0, 1, 1), 'night': (.55, .18, .85, .88), 'dread': (.7, .26, .78, .8)}   # edge darkness, shadow crush, color strength, brightness
def grade(a, name):
    vig, crush, sat, ex = LEVEL[name]; y, x = np.ogrid[:T, :W]; d = np.sqrt(((x - W / 2) / (W * .6)) ** 2 + ((y - T * .4) / (T * .6)) ** 2)
    a = a * np.clip(1 - vig * np.clip(d - .35, 0, 1) * 1.6, 0, 1)[..., None].astype(F) * ex; a = np.where(a < .5, a * (1 - crush * (1 - a * 2)), a)
    h = cv2.cvtColor(np.clip(a, 0, 1).astype(F), cv2.COLOR_RGB2HSV); h[..., 1] *= sat; return np.clip(cv2.cvtColor(h, cv2.COLOR_HSV2RGB), 0, 1)
rg = np.random.default_rng(3); RAIN = [(rg.uniform(0, W), rg.uniform(0, T), rg.uniform(26, 80), rg.uniform(1500, 2600), rg.uniform(.05, .17)) for _ in range(330)]
def rain(t):
    m = np.zeros((T, W), np.uint8)
    for x, y, l, s, b in RAIN: yy = (y + t * s) % (T + 120) - 100; xx = (x - t * s * .09) % W; cv2.line(m, (int(xx), int(yy)), (int(xx - l * .09), int(yy + l)), int(b * 255), 2 if b > .13 else 1, cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), .7).astype(F)[..., None] / 255 * F([.75, .9, 1.])
dz = np.random.default_rng(1987); DROPS = np.column_stack([dz.uniform(-100, W / 2 + 100, 260), dz.uniform(0, T / 2, 260), dz.uniform(6, 16, 260), dz.uniform(500, 800, 260), dz.uniform(.10, .30, 260)])
def drizzle(t):
    m = np.zeros((T // 2, W // 2), F)
    for x, y, l, v, a in DROPS: q = (y + v * t) % (T / 2 + 120) - 60; cv2.line(m, (int(x), int(q)), (int(x + .05 * l), int(q + l)), float(a), 1, cv2.LINE_AA)
    return cv2.resize(cv2.GaussianBlur(m, (0, 0), .7), (W, T))[..., None] * F([200, 210, 210]) * .45 / 255
GR = [cv2.resize(np.random.default_rng(1987 + i).normal(0, 1, (T // 2, W // 2)).astype(F), (W, T))[..., None] for i in range(4)]
def frame(a, s, t, d, k, L):
    """a: one frame, RGB 0 to 1, any size. t: seconds into the shot. d: its length. k: frame number"""
    if L is not None: a = cube(a, L)
    u = min(1, t / d); u = u * u * (3 - 2 * u) if s.get('ease') else u; z = s['push'][0] + (s['push'][1] - s['push'][0]) * u; h, w = a.shape[:2]; r = max(W / w, T / h) * z
    a = cv2.warpAffine(a.astype(F), F([[r, 0, W / 2 - r * w / 2], [0, r, T / 2 - r * h / 2]]), (W, T), flags=cv2.INTER_LINEAR if s.get('ease') else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if s.get('flicker'): a = a * (1 + .022 * math.sin(t * 5.1) + .012 * math.sin(t * 13.7))
    if s.get('glow'): g = cv2.resize(np.clip(a - .45, 0, 1), (W // 8, T // 8), interpolation=cv2.INTER_AREA); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 26 / 8), (W, T)); a = 1 - (1 - np.clip(a, 0, 1)) * (1 - np.clip(g * s['glow'], 0, 1))
    if s.get('grade'): a = grade(a, s['grade'])
    if s.get('weather') == 'rain': a = np.clip(a + rain(t) * s['weather_strength'], 0, 1)
    if s.get('weather') == 'drizzle': a = a + drizzle(t)
    if s.get('grain'): l = a @ F([.3, .59, .11]); a = a + GR[k % 4] * (s['grain'] * (.35 + l * (1 - l) * 3)[..., None] if s.get('soft_grain') else s['grain'])
    return (np.clip(a, 0, 1) * 255).astype(np.uint8)
def main():
    if len(sys.argv) != 4: sys.exit(__doc__)
    src, out, name = sys.argv[1:]; A = json.loads((H / 'settings.json').read_text()).get('finish') or sys.exit('This look was only tested as still pictures, so it has no finish.')
    if name not in A: sys.exit('Finishes in this look: ' + ', '.join(A))
    s = A[name]; L = load_cube(H / s['cube']) if s.get('cube') else None; fps = s.get('fps', 30)
    if Path(src).suffix.lower() in ('.png', '.jpg', '.jpeg'): cv2.imwrite(out, frame(cv2.imread(src)[..., ::-1].astype(F) / 255, s, 1, 5, 0, L)[..., ::-1]); return print('saved', out)
    c = cv2.VideoCapture(src); f0 = c.get(cv2.CAP_PROP_FPS); n = int(c.get(cv2.CAP_PROP_FRAME_COUNT))
    if not n: sys.exit(f'Could not read {src}')
    sp = s.get('speed', 1); d = n / f0 / sp
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{T}', '-r', str(fps), '-i', '-', '-i', src, '-map', '0:v', *(['-map', '1:a?', '-c:a', 'aac'] if sp == 1 else []), '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    at = -1; im = None
    for k in range(int(d * fps)):
        t = k / fps; q = min(n - 1, int(t * sp * f0 + 1e-3))
        while at < q:
            ok, x = c.read(); at += 1
            if ok: im = x[..., ::-1].astype(F) / 255
        p.stdin.write(frame(im, s, t, d, k, L).tobytes())
    p.stdin.close(); sys.exit(p.wait()) if p.wait() else print('saved', out)
if __name__ == '__main__': main()
