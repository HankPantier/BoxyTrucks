# Custom YouTube Shorts thumbnail (Experiment D, Dec 3, 2026).
# YouTube (Creator Insider, Nov 27, 2026): Shorts thumbnails are 9:16, but grids and shelves crop them,
# so keep everything important inside the centre 2:3 area. On 1080x1920 that is y 150-1770.
# Usage: python3 scripts/make_short_thumb.py <photo> "<kicker>" "<hook text>" <out.jpg> [focus_x 0-1]
import sys
from PIL import Image, ImageDraw, ImageFont
W, H, SAFE_T, SAFE_B = 1080, 1920, 150, 1770
F = '/usr/share/fonts/opentype/inter/'
BRASS, BONE, INK = (201, 168, 106), (247, 244, 238), (14, 15, 14)
photo, kicker, hook, out = sys.argv[1:5]; fx = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
im = Image.open(photo).convert('RGB'); s = max(W / im.width, H / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
l = int(max(0, min(im.width - W, im.width * fx - W / 2))); im = im.crop((l, (im.height - H) // 2, l + W, (im.height - H) // 2 + H))
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = Image.new('L', (1, H))
for y in range(H):
    a = max(0, (y - 900) / (SAFE_B - 900)) ** 1.1 * 235 if y > 900 else 0
    t = max(0, (380 - y) / 380) * 170
    g.putpixel((0, y), int(min(240, a + t)))
ov.paste(Image.new('RGBA', (W, H), INK + (255,)), (0, 0), g.resize((W, H)))
im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); d = ImageDraw.Draw(im)
x = 72; y0 = SAFE_T + 60
d.rectangle([x, y0, x + 40, y0 + 40], outline=BRASS, width=4); d.rectangle([x, y0 + 19, x + 40, y0 + 22], fill=BRASS)
d.text((x + 58, y0 + 2), 'BOXY TRUCKS', font=ImageFont.truetype(F + 'Inter-Bold.otf', 36), fill=BONE)
def wrap(text, font, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]
size = 132
while True:
    fh = ImageFont.truetype(F + 'InterDisplay-Bold.otf', size); lines = wrap(hook, fh, W - 2 * x)
    if len(lines) <= 4 or size <= 92: break
    size -= 8
lh = int(size * 1.04); yb = SAFE_B - 70; y = yb - lh * len(lines)
fk = ImageFont.truetype(F + 'Inter-SemiBold.otf', 40); d.text((x, y - 66), kicker.upper(), font=fk, fill=BRASS)
for ln in lines: d.text((x, y), ln, font=fh, fill=BONE); y += lh
im.save(out, quality=90); print(out)
