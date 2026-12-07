"""Builds transparent sprites (knight + stone obstacles) for the web game."""
from collections import deque
import numpy as np
from PIL import Image, ImageFilter

OUT = "web/assets/"
SRC = "/Users/ivanwidjanarko/.cursor/projects/Users-ivanwidjanarko-Desktop-Escape-Hope/assets/image-d45c7b3f-4c0c-49b1-a2d2-261b0945253e.png"


def knock_out_background(im, tol):
    """Flood fill near-white pixels connected to the image border -> transparent."""
    a = np.array(im.convert("RGBA"))
    h, w, _ = a.shape
    white = (a[..., :3] >= 255 - tol).all(axis=2)
    seen = np.zeros((h, w), bool)
    q = deque()
    for x in range(w):
        q.extend([(0, x), (h - 1, x)])
    for y in range(h):
        q.extend([(y, 0), (y, w - 1)])
    while q:
        y, x = q.popleft()
        if 0 <= y < h and 0 <= x < w and not seen[y, x] and white[y, x]:
            seen[y, x] = True
            q.extend([(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)])
    a[seen, 3] = 0
    out = Image.fromarray(a)
    # soften the jagged edge a little
    alpha = out.getchannel("A").filter(ImageFilter.GaussianBlur(1.2))
    out.putalpha(alpha)
    return out


knight = knock_out_background(Image.open("web/assets/calvinknight.png"), 45)
bbox = knight.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
knight = knight.crop(bbox)
s = 160 / max(knight.size)
knight = knight.resize((round(knight.width * s), round(knight.height * s)), Image.LANCZOS)
knight.save(OUT + "knight_clear.png")

stones = knock_out_background(Image.open(SRC), 30)
regions = {  # name: (x0, y0, x1, y1) in the source layout
    "stone_triangle": (0, 0, 330, 232),
    "stone_square": (330, 0, 678, 232),
    "stone_wide": (0, 232, 480, 452),
    "stone_circle": (480, 232, 678, 452),
}
for name, box in regions.items():
    part = stones.crop(box)
    # keep only the widest horizontal run of non-empty columns (drops slivers of neighbours)
    cols = (np.array(part.getchannel("A")) > 20).any(axis=0)
    best, start = (0, 0), None
    for i, v in enumerate(list(cols) + [False]):
        if v and start is None:
            start = i
        if not v and start is not None:
            best = max(best, (i - start, start))
            start = None
    part = part.crop((best[1], 0, best[1] + best[0], part.height))
    part = part.crop(part.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    part.save(OUT + name + ".png")
    print(name, part.size)
print("knight", knight.size)
