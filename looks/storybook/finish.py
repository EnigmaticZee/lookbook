#!/usr/bin/env python3
"""The last step of the Storybook look: enlarge, sharpen, film grain, and a figure of light if you want one. Free, runs on your computer.

  python3 finish.py clip.mp4 finished.mp4
  python3 finish.py clip.mp4 finished.mp4 --light 0.5 0.9 0.24     foot point from the left, from the top, and height
Needs: pip install numpy opencv-python, and ffmpeg."""
import argparse, json, subprocess
from pathlib import Path
import cv2, numpy as np
S = json.loads((Path(__file__).resolve().parent / 'settings.json').read_text())['finish']; W, H = 1080, 1920; F = np.float32
def light(im, x, y, h, t):
    """a soft upright glow with no body and no outline. x, y: its foot point. h: its height. All in pixels"""
    q = 4; Y, X = np.mgrid[0:H // q, 0:W // q].astype(F); X = X * q + q / 2; Y = Y * q + q / 2; b = 1 + .05 * np.sin(t * 1.7) + .03 * np.sin(t * 4.1); dx = X - x; dy = Y - (y - h * .5); g = lambda a, s: np.exp(-(dx / (a * h)) ** 2 - (dy / (s * h)) ** 2)
    L = sum(m[..., None] * F(c) / 255 * a * b for m, c, a in ((g(.17, .36), (215, 242, 255), .78), (g(.34, .56), (150, 215, 255), .55), (g(.95, 1.), (90, 165, 235), .30), (np.exp(-(dx / (h * .75)) ** 2 - ((Y - y) / (h * .13)) ** 2), (120, 195, 255), .5)))
    L = cv2.resize(np.clip(L, 0, 1).astype(F), (W, H)); s = cv2.resize((1 - .18 * g(2.2, 2.)).astype(F), (W, H))[..., None]; return 255 - (255 - im * s) * (1 - L)
P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); P.add_argument('clip'); P.add_argument('out'); P.add_argument('--light', type=float, nargs=3); a = P.parse_args()
c = cv2.VideoCapture(a.clip); fps = c.get(cv2.CAP_PROP_FPS) or S['fps']; r = np.random.default_rng(3); k = 0
G = [cv2.resize(cv2.GaussianBlur(r.normal(0, S['grain'], (1280, 720)).astype(F), (0, 0), .7), (W, H))[..., None] for _ in range(6)]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', a.out], stdin=subprocess.PIPE)
while True:
    ok, x = c.read()
    if not ok: break
    h, w = x.shape[:2]; z = max(W / w, H / h); f = cv2.resize(x.astype(F), (round(w * z), round(h * z)), interpolation=cv2.INTER_CUBIC); oy, ox = (f.shape[0] - H) // 2, (f.shape[1] - W) // 2; f = f[oy:oy + H, ox:ox + W]
    f = np.clip(f + S['sharpen'] * (f - cv2.GaussianBlur(f, (0, 0), S['sharpen_radius'] * 1.5)), 0, 255)   # the radius was set on a 720-wide picture
    if a.light: f = light(f, a.light[0] * W, a.light[1] * H, a.light[2] * H, k / fps)
    p.stdin.write((f + G[k // 2 % 6]).clip(0, 255).astype(np.uint8).tobytes()); k += 1
p.stdin.close(); p.wait(); print('saved' if k and not p.returncode else 'nothing saved: could not read', a.out if k else a.clip)
