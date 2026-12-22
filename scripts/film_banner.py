"""Builds the animated profile banner from the TAYGUN film.

Usage: python scripts/film_banner.py <film.mp4> <output.webp> [still_dir]
Needs ffmpeg, Pillow, numpy and the Bahnschrift font (Windows).
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 600
FW, FH = 1066, 600
START, LENGTH = 30.6, 4.7  # seconds: whole aircraft -> exploded view
BURST = 41  # frame index where the parts separate

film, out = sys.argv[1], sys.argv[2]
raw = subprocess.run(
    ["ffmpeg", "-v", "error", "-ss", str(START), "-t", str(LENGTH), "-i", film,
     "-vf", f"scale={FW}:{FH}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
    capture_output=True, check=True).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, FH, FW, 3)


def font(size, style):
    f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", size)
    f.set_variation_by_name(style)
    return f


NAME, ROLE, AREAS, CUT = font(118, "SemiBold"), font(38, "Light"), font(27, "Light"), font(24, "Regular")

# Fade the left edge into black and hide the film's own caption (bottom left).
yy, xx = np.mgrid[0:FH, 0:FW]
mask = np.clip((xx - 130) / 180, 0, 1) ** 1.2
mask *= np.clip(np.maximum(np.abs(xx - 150) / 190, np.abs(yy - 541) / 26) * 3 - 2, 0, 1)
mask = mask[..., None]


def compose(frame, caption):
    canvas = np.zeros((H, W, 3), np.uint8)
    canvas[:, W - FW:] = (frame * mask).astype(np.uint8)
    im = Image.fromarray(canvas)
    d = ImageDraw.Draw(im)
    d.text((70, 168), "Ali Şimşek", font=NAME, fill=(244, 246, 248))
    d.text((74, 316), "Software Engineering student", font=ROLE, fill=(196, 203, 210))
    d.text((74, 368), "UAV simulation  /  computer vision  /  full-stack", font=AREAS, fill=(150, 159, 168))
    d.rectangle((74, 440, 118, 443), fill=(238, 106, 32))
    d.text((74, 458), caption, font=CUT, fill=(238, 130, 64))
    return im


n = len(frames)
steps = [(i, 80) for i in range(0, n, 2)]
steps[-1] = (steps[-1][0], 900)  # hold on the exploded view
opened = len(steps) - 1
steps += [(i, 80) for i in range(n - 1, 0, -4)] + [(0, 700)]  # reassemble faster, hold
images = [compose(frames[i], "One aircraft" if i < BURST else "501 parts") for i, _ in steps]
images[0].save(out, save_all=True, append_images=images[1:], duration=[t for _, t in steps],
               loop=0, quality=62, method=3)
if len(sys.argv) > 3:
    images[0].save(f"{sys.argv[3]}/hero_closed.png")
    images[opened].save(f"{sys.argv[3]}/hero_open.png")
