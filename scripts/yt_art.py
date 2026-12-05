"""Render SJ Catalyst channel art: banner, avatar and episode-1 thumbnails.

    python3.13 scripts/yt_art.py

Writes to dist/youtube/. Palette: navy ground, white type, a red reserved
for mistakes and a green reserved for checks, so the colour itself says
"wrong" or "right".
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
OUT = "dist/youtube"; os.makedirs(OUT, exist_ok=True)
NAVY = (14, 27, 48); NAVY2 = (24, 44, 76); WHITE = (245, 247, 250); MUTED = (150, 165, 190)
RED = (229, 62, 62); GREEN = (46, 170, 110); AMBER = (245, 176, 65); GRID = (210, 216, 226)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
M = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; MB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def f(path, size): return ImageFont.truetype(path, size)

def ground(w, h):
    im = Image.new("RGB", (w, h), NAVY)
    glow = Image.new("RGB", (w, h), NAVY); d = ImageDraw.Draw(glow)
    d.ellipse([int(w * .45), int(-h * .4), int(w * 1.3), int(h * 1.1)], fill=NAVY2)
    return Image.blend(im, glow.filter(ImageFilter.GaussianBlur(max(w, h) // 8)), .9)

def sheet(w, rows, hl=None, typed=None, blur=False):
    """A small rendered spreadsheet. hl: {row_index: colour} rings; typed: (row, text)."""
    rh = 46; h = rh * (len(rows) + 1) + 2
    im = Image.new("RGB", (w, h), WHITE); d = ImageDraw.Draw(im)
    cols = [0, int(w * .22), int(w * .52), int(w * .76), w]
    d.rectangle([0, 0, w, rh], fill=(31, 58, 95))
    for k, t in enumerate(["Invoice", "Customer", "Net", "Gross"]):
        d.text((cols[k] + 12, 10), t, font=f(B, 22), fill=WHITE)
    for i, row in enumerate(rows):
        y = rh * (i + 1)
        d.line([(0, y), (w, y)], fill=GRID, width=2)
        for k, t in enumerate(row):
            d.text((cols[k] + 12, y + 10), t, font=f(M, 22), fill=(30, 35, 45))
    for x in cols[1:-1]: d.line([(x, 0), (x, h)], fill=GRID, width=2)
    if blur:  # keep the shape of the table, hide the answers
        body = im.crop((0, rh, w, h)).filter(ImageFilter.GaussianBlur(7)); im.paste(body, (0, rh)); d = ImageDraw.Draw(im)
    for i, col in (hl or {}).items():
        y = rh * (i + 1)
        d.rounded_rectangle([4, y + 3, w - 4, y + rh - 3], radius=10, outline=col, width=6)
    return im

def shadow_paste(base, img, xy, r=18):
    x, y = xy
    sh = Image.new("RGBA", (img.width + 120, img.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([60, 76, 60 + img.width, 76 + img.height], radius=r, fill=(0, 0, 0, 190))
    sh = sh.filter(ImageFilter.GaussianBlur(28)); base.paste(sh, (x - 60, y - 60), sh)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width, img.height], radius=r, fill=255)
    base.paste(img, (x, y), m)

def outlined(d, xy, text, font, fill, stroke=6):
    d.text(xy, text, font=font, fill=fill, stroke_width=stroke, stroke_fill=(6, 12, 24))

# These rows are copied from dist/youtube/ep01-meridian-sales-register.xlsx so the
# thumbnail matches what the viewer sees in the video.
ROWS = [("INV-1046", "Orchid Florist", "4,100", "4,469.00"), ("INV-1047", "Kopi Corner", "1,890", "2,060.10"),
        ("INV-1047", "Kopi Corner", "1,890", "2,060.10"), ("INV-1052", "Ng & Co", "6,200", "7,258.00"),
        ("TOTAL", "", "", "=SUM(D5:D24)")]

# ---------------- banner 2560x1440, text inside the 1546x423 safe area ----------------
W, H = 2560, 1440
im = ground(W, H); d = ImageDraw.Draw(im)
sx, sy, sw, sh_ = (W - 1546) // 2, (H - 423) // 2, 1546, 423
d.text((sx + 10, sy + 40), "AI on real office work.", font=f(B, 92), fill=WHITE)
d.text((sx + 10, sy + 160), "Checked by hand.", font=f(B, 92), fill=GREEN)
d.text((sx + 14, sy + 300), "New video every week", font=f(R, 46), fill=MUTED)
# decorative rows outside the safe area on wide screens only
deco = sheet(700, ROWS[:4], hl={1: RED, 2: RED})
deco = deco.resize((560, int(560 * deco.height / deco.width)))
shadow_paste(im, deco, (W - 560 - 120, sy + 30))
im.save(f"{OUT}/banner.png")

# ---------------- avatar 800x800 ----------------
A = 800; im = ground(A, A); d = ImageDraw.Draw(im)
d.ellipse([60, 60, A - 60, A - 60], fill=NAVY2)
d.text((A // 2, A // 2 - 40), "SJ", font=f(B, 300), fill=WHITE, anchor="mm")
d.line([(250, 560), (340, 640), (560, 470)], fill=GREEN, width=44, joint="curve")
im.save(f"{OUT}/avatar.png")

# ---------------- thumbnails 1280x720 ----------------
TW, TH = 1280, 720
# A: three red circles, "3 HIDDEN MISTAKES"
im = ground(TW, TH); d = ImageDraw.Draw(im)
s = sheet(760, ROWS, hl={1: RED, 3: RED, 4: RED}, blur=True)
shadow_paste(im, s, (480, 410))
outlined(d, (50, 60), "3 HIDDEN", f(B, 112), WHITE)
outlined(d, (50, 185), "MISTAKES", f(B, 112), RED)
outlined(d, (56, 330), "Can AI find them?", f(B, 44), AMBER, 4)
im.save(f"{OUT}/ep01-thumb-a.png")

# B: vague prompt vs specific prompt, "ONE SENTENCE"
im = ground(TW, TH); d = ImageDraw.Draw(im)
def bubble(x, y, w, h, text, mark, col, size):
    d.rounded_rectangle([x, y, x + w, y + h], radius=28, fill=WHITE)
    yy = y + 26
    for line in text: d.text((x + 30, yy), line, font=f(R, size), fill=(30, 35, 45)); yy += size + 12
    d.ellipse([x + w - 92, y - 40, x + w + 28, y + 80], fill=col)
    d.text((x + w - 32, y + 20), mark, font=f(B, 70), fill=WHITE, anchor="mm")
bubble(60, 300, 430, 130, ["Check this for", "errors."], "✗", RED, 40)
bubble(560, 230, 660, 360, ["Check three things:", "1. Does every total", "    cover every row?", "2. Any formula typed over?", "3. Any duplicate invoice?", "If unsure, say so."], "✓", GREEN, 32)
outlined(d, (60, 60), "ONE SENTENCE", f(B, 110), WHITE)
outlined(d, (64, 470), "changed what", f(B, 50), MUTED, 4)
outlined(d, (64, 540), "AI found", f(B, 70), AMBER, 5)
im.save(f"{OUT}/ep01-thumb-b.png")

# C: magnified cell, "AI MISSED THIS?"
im = ground(TW, TH); d = ImageDraw.Draw(im)
cell = Image.new("RGB", (620, 300), WHITE); cd = ImageDraw.Draw(cell)
cd.rectangle([0, 0, 619, 299], outline=AMBER, width=10)
cd.text((310, 105), "7,258.00", font=f(MB, 96), fill=(30, 35, 45), anchor="mm")
cd.text((310, 215), "should be 6,758.00", font=f(M, 40), fill=RED, anchor="mm")
shadow_paste(im, cell, (600, 250), r=8)
d.text((600, 190), "F18", font=f(MB, 44), fill=MUTED)
outlined(d, (50, 80), "AI", f(B, 150), WHITE)
outlined(d, (50, 245), "MISSED", f(B, 112), AMBER)
outlined(d, (50, 375), "THIS?", f(B, 112), WHITE)
outlined(d, (56, 540), "A S$500 typo, hiding", f(B, 40), MUTED, 4)
im.save(f"{OUT}/ep01-thumb-c.png")
print("rendered:", sorted(os.listdir(OUT)))
