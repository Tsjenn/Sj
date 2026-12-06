#!/usr/bin/env python3.13
"""Mandarin two-character Short: 小雅 (a stylish girl) asks 阿星 (a friendly alien)
"全世界最有营养的食物是什么？"  1080x1920, ~50 s, speech bubbles + music, no voice.

    python3.13 scripts/zh_duo_food.py            # -> dist/youtube-zh/zh-duo-food.mp4
    python3.13 scripts/zh_duo_food.py --stills   # character sheet + key frames to the scratchpad

Facts (checked against two or more reports, 6 Dec 2026):
  - Researchers scored 1,000+ RAW foods by how often each appears in food
    combinations that meet, but don't exceed, daily nutrient needs
    (Kim et al., PLOS ONE 2015, "Uncovering the Nutritional Landscape of Food");
    BBC Future (2018) published the resulting top-100 list.
  - Top 5: 1 almonds, 2 cherimoya, 3 ocean perch, 4 flatfish, 5 chia seeds.
  - Broccoli #94, sweet potato #100.
  - Pork fat is on the list (its exact rank is NOT used: only one source found).
  - Adult flatfish have both eyes on one side; cherimoya and 释迦 (sugar apple)
    are both Annona.
  Almond is written 巴旦木（扁桃仁）, never bare 杏仁 (also means bitter apricot kernel).
Characters are original designs drawn with Pillow at 2x and downscaled.
"""
import math, os, random, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from book_clips import music as make_music

W, H, FPS, S = 1080, 1920, 30, 2
ZH = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
def FZ(size): return ImageFont.truetype(ZH, size)
INK = (28, 24, 48); WHITE = (255, 255, 255); NAVY = (26, 34, 72); CYAN = (110, 235, 225); GOLD = (255, 200, 70)
CORAL = (240, 108, 130); SKIN = (252, 218, 198); HAIR = (58, 36, 34)
NO_START = set("，。！？、：；”’）》…—")
OUT = "dist/youtube-zh"

# ------------------------------------------------------------------ helpers
def canvas(w, h): return Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
def sc(box): return [v * S for v in box]
def down(im): return im.resize((im.width // S, im.height // S), Image.LANCZOS)

def wrap_cjk(d, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for ch in para:
            if d.textlength(cur + ch, font=font) > maxw and cur:
                if ch in NO_START: cur += ch; continue
                lines.append(cur); cur = ch
            else: cur += ch
        lines.append(cur)
    return lines

def with_alpha(im, a):
    if a >= 1: return im
    im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a))); return im

# ------------------------------------------------------------------ 3D-look shading: each part is lit as a soft, rounded solid
import numpy as np
LIGHT = np.array([-0.45, -0.62, 0.64]); LIGHT = LIGHT / np.linalg.norm(LIGHT)
def _box(x, r, axis):
    r = max(1, int(r)); c = np.cumsum(np.pad(x, [(r + 1, r) if i == axis else (0, 0) for i in range(2)], mode="edge"), axis=axis, dtype=np.float64)
    hi = np.take(c, np.arange(2 * r + 1, c.shape[axis]), axis=axis); lo = np.take(c, np.arange(0, c.shape[axis] - 2 * r - 1), axis=axis)
    return ((hi - lo) / (2 * r + 1)).astype(np.float32)
def fblur(x, sigma):
    """Float Gaussian blur (three box passes per axis): smooth heights, no 8-bit banding."""
    r = max(1, int(sigma * 0.95))
    for _ in range(3): x = _box(_box(x, r, 0), r, 1)
    return x
def puff(layer, r=30, spec=0.35, shin=22, rim=0.22, depth=1.0, amb=0.6):
    a = layer.getchannel("A")
    h = fblur(np.asarray(a, np.float32) / 255, r)
    gy, gx = np.gradient(h * depth * r * 2.2)
    n = np.dstack([-gx, -gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    ndl = np.clip(n @ LIGHT, 0, 1)
    shade = amb + (1.12 - amb) * ndl
    rz = np.clip(2 * ndl * n[..., 2] - LIGHT[2], 0, 1)
    hi = spec * rz ** shin + rim * (1 - n[..., 2]) ** 2 * 0.6
    rgb = np.asarray(layer.convert("RGB"), np.float32) * shade[..., None] + 255 * hi[..., None]
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA"); out.putalpha(a); return out

def solid(base, draw, r=30, spec=0.35, shin=22, shadow=0.28, **kw):
    lay = canvas(GW, GH); draw(ImageDraw.Draw(lay))
    if shadow:
        sh = Image.new("RGBA", lay.size, (40, 20, 50, 0))
        sh.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(10 * S)).point(lambda v: int(v * shadow)))
        base.alpha_composite(sh, (5 * S, 9 * S))
    base.alpha_composite(puff(lay, r * S, spec, shin, **kw))

# ------------------------------------------------------------------ 小雅 (girl), 440x600 sprite
GW, GH = 440, 600
SKIN2 = (238, 198, 178)
def girl_parts():
    base = canvas(GW, GH)
    def hair_back(d):
        d.ellipse(sc([88, 80, 352, 340]), fill=HAIR)
        d.polygon(sc([92, 190, 348, 190, 368, 330, 382, 470, 360, 540, 330, 520, 300, 556, 140, 556, 110, 520, 80, 540, 58, 470, 72, 330]), fill=HAIR)
    solid(base, hair_back, 40, 0.30, 14, shadow=0)
    solid(base, lambda d: d.rectangle(sc([198, 300, 242, 440]), fill=SKIN2), 10, 0.1, amb=0.8)
    solid(base, lambda d: d.rounded_rectangle(sc([50, 420, 390, 680]), radius=100 * S, fill=CORAL), 40, 0.25)
    solid(base, lambda d: d.polygon(sc([150, 420, 290, 420, 220, 520]), fill=(255, 250, 246)), 12, 0.1)
    solid(base, lambda d: d.polygon(sc([186, 420, 254, 420, 220, 478]), fill=SKIN2), 10, 0.1, shadow=0)
    solid(base, lambda d: (d.polygon(sc([150, 420, 196, 420, 220, 520, 176, 600]), fill=(220, 86, 110)),
                           d.polygon(sc([290, 420, 244, 420, 220, 520, 264, 600]), fill=(220, 86, 110))), 14, 0.25)
    solid(base, lambda d: d.ellipse(sc([213, 469, 227, 483]), fill=GOLD), 4, 0.9, 30, shadow=0.2)
    solid(base, lambda d: d.ellipse(sc([138, 128, 302, 336]), fill=SKIN), 55, 0.18, 18, amb=0.8)        # face
    bl = canvas(GW, GH); bd = ImageDraw.Draw(bl)
    for cx in (170, 270): bd.ellipse(sc([cx - 20, 270, cx + 20, 292]), fill=(255, 130, 140, 120))
    base.alpha_composite(bl.filter(ImageFilter.GaussianBlur(4 * S)))
    d = ImageDraw.Draw(base)
    d.line(sc([221, 262, 217, 279]), fill=(222, 160, 140), width=3 * S)
    for cx in (184, 256): d.arc(sc([cx - 22, 202, cx + 22, 218]), 200, 340, fill=HAIR, width=4 * S)
    def bangs(d):
        d.chord(sc([124, 92, 316, 300]), 180, 360, fill=HAIR)
        d.polygon(sc([170, 197, 270, 197, 236, 150, 220, 140, 204, 150]), fill=(0, 0, 0, 0))
        d.chord(sc([150, 150, 230, 250]), 180, 270, fill=HAIR); d.chord(sc([210, 150, 290, 250]), 270, 360, fill=HAIR)
        d.polygon(sc([128, 180, 156, 166, 150, 260, 144, 330, 128, 390, 108, 350, 118, 260]), fill=HAIR)
        d.polygon(sc([312, 180, 284, 166, 290, 260, 296, 330, 312, 390, 332, 350, 322, 260]), fill=HAIR)
    solid(base, bangs, 18, 0.45, 12, shadow=0.35)
    solid(base, lambda d: [d.ellipse(sc([cx - 11, 300, cx + 11, 326]), outline=GOLD, width=5 * S) for cx in (140, 300)], 3, 0.9, 30, shadow=0.2)
    eo = canvas(GW, GH); e = ImageDraw.Draw(eo)
    for cx in (184, 256):
        e.arc(sc([cx - 24, 214, cx + 24, 250]), 200, 340, fill=(236, 150, 160), width=6 * S)
    eye = canvas(GW, GH); ed = ImageDraw.Draw(eye)
    for cx in (184, 256): ed.ellipse(sc([cx - 22, 224, cx + 22, 258]), fill=WHITE)
    eo.alpha_composite(puff(eye, 8 * S, 0.0, 10, rim=0.1))
    iris = canvas(GW, GH); idr = ImageDraw.Draw(iris)
    for cx in (184, 256): idr.ellipse(sc([cx - 15, 224, cx + 15, 258]), fill=(110, 64, 48)); idr.ellipse(sc([cx - 8, 233, cx + 8, 249]), fill=(20, 14, 14))
    eo.alpha_composite(puff(iris, 7 * S, 0.9, 40))
    e = ImageDraw.Draw(eo)
    for cx in (184, 256):
        e.ellipse(sc([cx - 9, 229, cx - 1, 237]), fill=WHITE); e.ellipse(sc([cx + 4, 246, cx + 8, 250]), fill=WHITE)
        e.arc(sc([cx - 24, 222, cx + 24, 262]), 190, 350, fill=(26, 16, 16), width=5 * S)
        flick = 1 if cx > 220 else -1
        for k in range(3): e.line(sc([cx + (18 + k * 3) * flick, 230 + k * 2, cx + (28 + k * 3) * flick, 222 + k * 3]), fill=(26, 16, 16), width=3 * S)
    ec = canvas(GW, GH); e = ImageDraw.Draw(ec)
    for cx in (184, 256): e.arc(sc([cx - 22, 228, cx + 22, 254]), 10, 170, fill=(26, 16, 16), width=5 * S)
    mc = canvas(GW, GH); m = ImageDraw.Draw(mc)
    m.chord(sc([202, 290, 238, 314]), 0, 180, fill=(214, 60, 92)); m.chord(sc([204, 293, 238, 305]), 180, 360, fill=(200, 52, 84))
    mc = puff(mc, 5 * S, 0.7, 30)
    mo = canvas(GW, GH); m = ImageDraw.Draw(mo)
    m.ellipse(sc([205, 292, 235, 320]), fill=(140, 36, 56)); m.chord(sc([210, 306, 230, 322]), 180, 360, fill=(240, 120, 140))
    mo = puff(mo, 5 * S, 0.4, 30)
    return finish(dict(base=base, eo=eo, ec=ec, mc=mc, mo=mo))

CHAR_SCALE = 1.3
def finish(parts):
    out = {}
    for k, v in parts.items():
        v = v.resize((int(GW * CHAR_SCALE), int(GH * CHAR_SCALE)), Image.LANCZOS)
        if k == "base":
            glow_ = Image.new("RGBA", v.size, (255, 255, 255, 0)); glow_.putalpha(v.getchannel("A").filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(5)).point(lambda a: int(a * 0.55)))
            glow_.alpha_composite(v); v = glow_
        out[k] = v
    return out

def star(d, cx, cy, r, fill):
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        pts += [cx + rr * math.cos(ang), cy + rr * math.sin(ang)]
    d.polygon(pts, fill=fill)

# ------------------------------------------------------------------ 阿星 (alien), 440x600 sprite
def alien_parts():
    base = canvas(GW, GH)
    sh = canvas(GW, GH); ImageDraw.Draw(sh).ellipse(sc([130, 560, 310, 592]), fill=(40, 30, 80, 90)); base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6 * S)))
    for tip in ((138, 56), (302, 56)):
        x0 = 178 if tip[0] < 220 else 262
        solid(base, lambda d, x0=x0, tip=tip: d.line(sc([x0, 150, *tip]), fill=(70, 170, 170), width=8 * S), 4, 0.4, shadow=0)
        g = canvas(GW, GH); ImageDraw.Draw(g).ellipse(sc([tip[0] - 32, tip[1] - 32, tip[0] + 32, tip[1] + 32]), fill=(255, 220, 80, 110))
        base.alpha_composite(g.filter(ImageFilter.GaussianBlur(9 * S)))
        solid(base, lambda d, tip=tip: d.ellipse(sc([tip[0] - 17, tip[1] - 17, tip[0] + 17, tip[1] + 17]), fill=GOLD), 9, 0.9, 30, shadow=0)
    solid(base, lambda d: (d.ellipse(sc([108, 428, 152, 502]), fill=(100, 205, 195)), d.ellipse(sc([288, 428, 332, 502]), fill=(100, 205, 195))), 18, 0.4)
    solid(base, lambda d: d.rounded_rectangle(sc([140, 390, 300, 545]), radius=62 * S, fill=(120, 220, 210)), 45, 0.55, 26)
    scr = canvas(GW, GH); sd = ImageDraw.Draw(scr); sd.rounded_rectangle(sc([182, 430, 258, 490]), radius=14 * S, fill=NAVY)
    base.alpha_composite(puff(scr, 6 * S, 0.8, 40)); star(ImageDraw.Draw(base), 220 * S, 460 * S, 20 * S, CYAN)
    solid(base, lambda d: d.ellipse(sc([66, 116, 374, 404]), fill=(146, 236, 222)), 85, 0.65, 30, shadow=0.3)     # head
    bl = canvas(GW, GH); bd = ImageDraw.Draw(bl)
    for cx in (152, 288): bd.ellipse(sc([cx - 22, 316, cx + 22, 336]), fill=(255, 150, 175, 170))
    base.alpha_composite(bl.filter(ImageFilter.GaussianBlur(3 * S)))
    eo = canvas(GW, GH); ey = canvas(GW, GH); e = ImageDraw.Draw(ey)
    for cx in (166, 274): e.ellipse(sc([cx - 36, 200, cx + 36, 296]), fill=(18, 20, 40))
    eo.alpha_composite(puff(ey, 22 * S, 0.9, 50, rim=0.35))
    e = ImageDraw.Draw(eo)
    for cx in (166, 274): e.ellipse(sc([cx - 20, 214, cx - 2, 236]), fill=WHITE); e.ellipse(sc([cx + 6, 262, cx + 16, 274]), fill=(180, 240, 255))
    ec = canvas(GW, GH); e = ImageDraw.Draw(ec)
    for cx in (166, 274): e.arc(sc([cx - 34, 226, cx + 34, 266]), 10, 170, fill=(18, 20, 40), width=7 * S)
    mc = canvas(GW, GH); ImageDraw.Draw(mc).arc(sc([200, 312, 240, 340]), 20, 160, fill=(18, 20, 40), width=5 * S)
    mo = canvas(GW, GH); m = ImageDraw.Draw(mo)
    m.ellipse(sc([200, 314, 240, 350]), fill=(18, 20, 40)); m.ellipse(sc([210, 330, 230, 346]), fill=(255, 130, 150))
    mo = puff(mo, 6 * S, 0.5, 30)
    return finish(dict(base=base, eo=eo, ec=ec, mc=mc, mo=mo))

# ------------------------------------------------------------------ food icons, 300x300
def icon(name):
    im = canvas(300, 300); d = ImageDraw.Draw(im)
    if name == "broccoli":
        d.polygon(sc([130, 170, 170, 170, 182, 270, 118, 270]), fill=(150, 200, 110))
        for x, y, r in ((95, 130, 50), (150, 100, 58), (205, 130, 50), (125, 165, 42), (180, 165, 42)):
            d.ellipse(sc([x - r, y - r, x + r, y + r]), fill=(46, 140, 70), outline=(30, 100, 50), width=3 * S)
    elif name == "chia":
        d.chord(sc([40, 90, 260, 270]), 0, 180, fill=(235, 220, 190)); d.ellipse(sc([40, 150, 260, 210]), fill=(245, 236, 214))
        rng = random.Random(5)
        for _ in range(70):
            x, y = rng.randint(60, 240), rng.randint(158, 202)
            d.ellipse(sc([x - 4, y - 3, x + 4, y + 3]), fill=rng.choice([(60, 60, 64), (120, 116, 110), (200, 196, 186)]))
    elif name in ("flatfish", "perch"):
        body = (200, 170, 120) if name == "flatfish" else (230, 90, 70)
        d.polygon(sc([40, 150, 0, 100, 0, 200]), fill=body)                         # tail
        d.ellipse(sc([30, 70 if name == "flatfish" else 95, 280, 230 if name == "flatfish" else 205]), fill=body)
        if name == "perch":
            d.polygon(sc([90, 100, 110, 60, 140, 95, 160, 55, 190, 95, 210, 62, 230, 105]), fill=(200, 60, 50))
            d.ellipse(sc([226, 128, 250, 152]), fill=WHITE); d.ellipse(sc([233, 134, 245, 146]), fill=INK)
        else:
            for x, y in ((110, 120), (150, 170), (190, 115), (90, 175), (160, 135)): d.ellipse(sc([x - 9, y - 7, x + 9, y + 7]), fill=(150, 120, 80))
            for x, y in ((224, 112), (244, 136)):                                      # both eyes on one side
                d.ellipse(sc([x - 13, y - 13, x + 13, y + 13]), fill=WHITE); d.ellipse(sc([x - 6, y - 6, x + 6, y + 6]), fill=INK)
    elif name == "cherimoya":
        d.ellipse(sc([60, 70, 240, 270]), fill=(150, 196, 90))
        for row in range(5):
            for col in range(5):
                x = 80 + col * 36 + (row % 2) * 18; y = 100 + row * 34
                if (x - 150) ** 2 / 95 ** 2 + (y - 170) ** 2 / 100 ** 2 < 0.8: d.arc(sc([x - 16, y - 16, x + 16, y + 16]), 0, 180, fill=(96, 140, 60), width=3 * S)
        d.rectangle(sc([144, 50, 156, 76]), fill=(110, 80, 50))
    elif name == "almond":
        for ox, oy, rot in ((0, 0, -20), (70, 30, 15), (-60, 40, 35)):
            a = canvas(300, 300); ad = ImageDraw.Draw(a)
            ad.ellipse(sc([105, 70, 195, 230]), fill=(196, 132, 80), outline=(150, 94, 54), width=3 * S)
            for k in range(4): ad.arc(sc([120 + k * 4, 90, 180 - k * 4, 220]), 250, 290, fill=(170, 110, 64), width=2 * S)
            a = a.rotate(rot, resample=Image.BICUBIC, center=(150 * S, 150 * S)); im.alpha_composite(a, (ox * S, oy * S))
    elif name == "lard":
        d.rounded_rectangle(sc([70, 80, 230, 270]), radius=24 * S, fill=(220, 236, 245), outline=(150, 170, 190), width=4 * S)
        d.rounded_rectangle(sc([80, 120, 220, 262]), radius=18 * S, fill=(252, 250, 244))
        d.rectangle(sc([60, 60, 240, 90]), fill=(210, 80, 80)); d.text((150 * S, 190 * S), "猪油", font=FZ(44 * S), fill=(150, 130, 110), anchor="mm")
    sh = Image.new("RGBA", im.size, (40, 20, 50, 0)); sh.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(8 * S)).point(lambda v: int(v * 0.3)))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.alpha_composite(sh, (6 * S, 10 * S)); out.alpha_composite(puff(im, 14 * S, 0.45, 24, amb=0.7))
    return down(out)

# ------------------------------------------------------------------ script: (speaker, text, card) ; card = (icon, rank label, name)
G, A = "g", "a"
LINES = [
    (G, "最有营养的食物？\n肯定是西兰花！", None),
    (A, "西兰花？\n只排第94名！", ("broccoli", "第94名", "西兰花")),
    (G, "谁排的？！", None),
    (A, "科学家给1000多种生的食物打分，\n看谁最能帮你补齐营养。", None),
    (A, "第5名：奇亚籽！", ("chia", "第5名", "奇亚籽")),
    (A, "第4名：比目鱼，\n两只眼睛长在同一边！", ("flatfish", "第4名", "比目鱼")),
    (A, "第3名：海鲈鱼（平鲉）！", ("perch", "第3名", "海鲈鱼（平鲉）")),
    (A, "第2名：毛叶番荔枝，\n释迦的亲戚！", ("cherimoya", "第2名", "毛叶番荔枝")),
    (G, "第1名呢？快说！", None),
    (A, "第1名：巴旦木（扁桃仁）！", ("almond", "第1名", "巴旦木（扁桃仁）")),
    (A, "还有惊喜：\n猪油也上榜了！", ("lard", "也上榜", "猪油")),
    (G, "那我天天吃猪油？", ("lard", "也上榜", "猪油")),
    (A, "不行！分数看的是“搭配”：\n和别的食物一起吃，\n能不能刚好补齐营养。", None),
    (G, "懂了！\n那第100名是谁？", None),
    (A, "你猜？\n答案在置顶留言！", None),
]
def dur(text): return max(1.2, len(text.replace("\n", "")) / 9 + 0.6)

# ------------------------------------------------------------------ layers
def background():
    im = Image.new("RGB", (1, H)); px = im.load()
    for y in range(H):
        k = y / (H - 1); px[0, y] = tuple(int(a + (b - a) * k) for a, b in zip((255, 222, 206), (196, 186, 255)))
    im = im.resize((W, H)).convert("RGBA"); g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for x, y, r in ((160, 420, 160), (930, 760, 220), (300, 1250, 140)): d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 70))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(im)
    d.text((W // 2, 110), "全世界最有营养的食物", font=FZ(66), fill=WHITE, anchor="ma", stroke_width=6, stroke_fill=INK)
    d.rounded_rectangle([370, 205, 710, 262], radius=28, fill=INK); d.text((W // 2, 216), "科学家排行榜", font=FZ(36), fill=GOLD, anchor="ma")
    return im

def bubble(spk, text):
    f = FZ(52); probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    lines = wrap_cjk(probe, text, f, 860); tw = max(probe.textlength(l, font=f) for l in lines)
    bw, bh = int(tw + 90), 66 * len(lines) + 70
    im = Image.new("RGBA", (W, bh + 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = max(40, min(W - 40 - bw, (300 if spk == G else 760) - bw // 2)); fill, col, edge = (WHITE, INK, (230, 120, 140)) if spk == G else (NAVY, WHITE, CYAN)
    tail = 250 if spk == G else 740
    d.text((x0 + 10, 0), "小雅" if spk == G else "阿星", font=FZ(36), fill=INK, stroke_width=3, stroke_fill=WHITE)
    d.rounded_rectangle([x0, 48, x0 + bw, 48 + bh], radius=36, fill=fill, outline=edge, width=5)
    d.polygon([(tail - 26, 48 + bh - 3), (tail + 26, 48 + bh - 3), (tail + (-30 if spk == G else 30), 48 + bh + 52)], fill=fill)
    y = 48 + 35
    for l in lines: d.text((x0 + 45, y), l, font=f, fill=col); y += 66
    return im

def card(ic, rank, name):
    im = Image.new("RGBA", (860, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 379], radius=40, fill=(255, 255, 255, 240), outline=INK, width=5)
    im.alpha_composite(icon(ic), (30, 40))
    d.text((360, 70), rank, font=FZ(96), fill=(230, 70, 90) if "名" in rank else (60, 140, 90), stroke_width=3, stroke_fill=WHITE)
    for i, l in enumerate(wrap_cjk(d, name, FZ(54), 470)): d.text((360, 200 + 66 * i), l, font=FZ(54), fill=INK)
    return im

# ------------------------------------------------------------------ timeline
def frames():
    bg = background(); gp, ap = girl_parts(), alien_parts()
    bub = [bubble(s, t) for s, t, _ in LINES]; cards = {}
    src = Image.new("RGBA", (W, 60), (0, 0, 0, 0))
    ImageDraw.Draw(src).text((W // 2, 0), "资料：BBC Future (2018)；Kim 等，PLOS ONE (2015)", font=FZ(32), fill=INK, anchor="ma")
    t0 = 0.0
    for i, (spk, text, cd) in enumerate(LINES):
        d_ = dur(text); n = int(d_ * FPS)
        if cd and cd not in cards: cards[cd] = card(*cd)
        fresh = cd is not None and (i == 0 or LINES[i - 1][2] != cd)
        for k in range(n):
            t = k / FPS; T = t0 + t; im = bg.copy()
            if i >= len(LINES) - 3: im.alpha_composite(src, (0, 292))
            if cd:
                u = min(1.0, t / 0.28) if fresh else 1.0
                sc_ = 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2 if u < 1 else 1.0   # ease-out-back
                c = cards[cd]
                if sc_ != 1.0:
                    c = c.resize((max(1, int(c.width * sc_)), max(1, int(c.height * sc_))), Image.BILINEAR)
                im.alpha_composite(with_alpha(c, min(1, u * 2)), (540 - c.width // 2, 520 - c.height // 2))
            for who, parts, x, y, amp in ((G, gp, -40, 930, 6), (A, ap, 470, 900, 14)):
                talking = spk == who and t < d_ * 0.8
                bob = int(math.sin(T * (5 if talking else 2) + (0 if who == G else 1.3)) * amp)
                blink = (T + (0 if who == G else 1.1)) % 3.2 < 0.12
                spr = parts["base"].copy(); spr.alpha_composite(parts["ec" if blink else "eo"])
                spr.alpha_composite(parts["mo" if talking and int(T * 8) % 2 else "mc"])
                im.alpha_composite(spr, (x, y + bob))
            b = bub[i]; a = min(1, t / 0.1)
            im.alpha_composite(with_alpha(b, a), (0, 950 - b.height + 40 - int((1 - a) * 20)))
            if fresh and t < 0.18:                                   # zoom punch when a card lands
                z = 1 + 0.035 * math.sin(math.pi * t / 0.18); zw, zh = int(W * z), int(H * z)
                im = im.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
            yield im.convert("RGB")
        t0 += d_

def cue_times():
    t0 = 0.0; pops, whooshes = [], []
    for i, (_, text, cd) in enumerate(LINES):
        pops.append(t0)
        if cd is not None and (i == 0 or LINES[i - 1][2] != cd): whooshes.append(t0)
        t0 += int(dur(text) * FPS) / FPS
    return pops, whooshes

def soundtrack(total, path):
    import wave
    import numpy as np
    from book_clips import MOODS, SR
    MOODS.setdefault("quick", (118, [146.83, 196.00, 174.61, 130.81], [587.33, 659.25, 783.99, 880.00, 987.77], 0.05, 0.08))
    make_music("quick", total + 0.5, path)
    with wave.open(path) as f: x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    x *= 0.6; pops, wh = cue_times()
    tp = np.arange(int(0.07 * SR)) / SR; pop = np.sin(2 * np.pi * (900 - 5000 * tp) * tp) * np.exp(-tp * 55) * 0.35
    tw = np.arange(int(0.3 * SR)) / SR; rng = np.random.default_rng(1); nz = rng.standard_normal(len(tw))
    nz = np.convolve(nz, np.ones(9) / 9, "same"); whoosh = nz * np.sin(np.pi * tw / 0.3) ** 2 * 0.22
    for t, s_ in [(p, pop) for p in pops] + [(w, whoosh) for w in wh]:
        k = int(t * SR); x[k:k + len(s_)] += s_[:max(0, len(x) - k)]
    with wave.open(path, "w") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())

def total_secs(): return sum(int(dur(t) * FPS) for _, t, _ in LINES) / FPS

def render():
    os.makedirs(OUT, exist_ok=True); total = total_secs()
    tmp = tempfile.mkdtemp(); wav = os.path.join(tmp, "m.wav"); soundtrack(total, wav)
    import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe(); out = f"{OUT}/zh-duo-food.mp4"
    p = subprocess.Popen([ff, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-filter_complex", "[0:v]format=yuv420p[v];[1:a]afade=t=out:st=%.2f:d=1[a]" % (total - 1),
                          "-map", "[v]", "-map", "[a]", "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                          "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for im in frames(): p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: sys.exit("ffmpeg failed")
    print(f"wrote {out} ({total:.1f}s, {os.path.getsize(out)/1e6:.1f} MB)")

if __name__ == "__main__":
    if "--stills" in sys.argv:
        pv = "/tmp/claude-0/s/393259524126/scratchpad/duo"; os.makedirs(pv, exist_ok=True)
        gp, ap = girl_parts(), alien_parts(); sheet = Image.new("RGBA", (GW * 4, GH), (230, 220, 250, 255))
        for i, (p, eye, mouth) in enumerate(((gp, "eo", "mc"), (gp, "ec", "mo"), (ap, "eo", "mc"), (ap, "ec", "mo"))):
            s = p["base"].copy(); s.alpha_composite(p[eye]); s.alpha_composite(p[mouth]); sheet.alpha_composite(s, (i * GW, 0))
        sheet.save(f"{pv}/sheet.png")
        want = {0: 20, 1: 30, 6: 30, 11: 20, 14: 40}; got = []
        fr = frames(); idx = 0; marks = {}
        t0 = 0
        for i, (_, t, _) in enumerate(LINES):
            if i in want: marks[t0 + want[i]] = i
            t0 += int(dur(t) * FPS)
        for f_i, im in enumerate(fr):
            if f_i in marks: got.append(im.resize((360, 640)))
            if len(got) == len(marks): break
        g = Image.new("RGB", (360 * len(got), 640))
        for i, im in enumerate(got): g.paste(im, (i * 360, 0))
        g.save(f"{pv}/keys.png"); print(pv, "seconds:", round(total_secs(), 1))
    else:
        render()
