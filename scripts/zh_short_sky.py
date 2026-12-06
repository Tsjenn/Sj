#!/usr/bin/env python3.13
"""Mandarin style-test Short: 天空为什么是蓝色的？ (1080x1920, ~26 s, on-screen text + music).

    python3.13 scripts/zh_short_sky.py            # -> dist/youtube-zh/zh-test-sky.mp4
    python3.13 scripts/zh_short_sky.py --stills   # a few stills to the scratchpad

Facts used (textbook physics, no statistics): sunlight mixes all visible colours;
air molecules scatter short wavelengths far more than long ones (Rayleigh
scattering); scattered blue light reaches the eye from every direction; at
sunset light crosses more air, so more blue is scattered away before it arrives.
Source to cite: NASA Space Place, "Why Is the Sky Blue?" (spaceplace.nasa.gov/blue-sky).
"""
import math, os, random, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from book_clips import music as make_music

W, H, FPS = 1080, 1920, 30
ZH = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
def FZ(size): return ImageFont.truetype(ZH, size)
WHITE = (250, 250, 252); INK = (12, 20, 40); GOLD = (255, 196, 70)
BLUE = (70, 150, 255); RED = (255, 80, 70)
RAINBOW = [(255, 70, 70), (255, 150, 50), (255, 225, 60), (80, 210, 100), (60, 170, 255), (80, 90, 240), (160, 90, 230)]
NO_START = set("，。！？、：；”’）》…—")
OUT = "dist/youtube-zh"

# ------------------------------------------------------------------ text
def wrap_cjk(d, text, font, maxw):
    """Wrap Chinese by character; never start a line with closing punctuation."""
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

def text_block(im, text, y, size, fill=WHITE, maxw=W - 140, stroke=5, alpha=1.0, gap=1.28):
    if alpha <= 0: return y
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer); f = FZ(size)
    for ln in wrap_cjk(d, text, f, maxw):
        d.text((W // 2, y), ln, font=f, fill=fill + (255,), anchor="ma", stroke_width=stroke, stroke_fill=INK + (255,))
        y += int(size * gap)
    if alpha < 1: layer.putalpha(layer.getchannel("A").point(lambda a: int(a * alpha)))
    im.paste(layer, (0, 0), layer); return y

def fade(t, start=0.0, dur=0.35): return max(0.0, min(1.0, (t - start) / dur))

# ------------------------------------------------------------------ backgrounds
def gradient(top, bottom):
    im = Image.new("RGB", (1, H)); px = im.load()
    for y in range(H):
        k = y / (H - 1); px[0, y] = tuple(int(a + (b - a) * k) for a, b in zip(top, bottom))
    return im.resize((W, H))

SKY = gradient((40, 110, 220), (150, 205, 255))
SPACE = gradient((8, 14, 34), (22, 34, 70))
DUSK = gradient((40, 40, 110), (255, 140, 60))

def glow(im, xy, r, col):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); x, y = xy
    d.ellipse([x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2], fill=col + (90,))
    g = g.filter(ImageFilter.GaussianBlur(r * 0.8)); im.paste(g, (0, 0), g)
    ImageDraw.Draw(im).ellipse([x - r, y - r, x + r, y + r], fill=col)

# ------------------------------------------------------------------ scenes (each: function of local time t)
random.seed(7)
MOLS = [(random.randint(330, 1000), random.randint(700, 1300)) for _ in range(26)]

def s_hook(t):
    im = SKY.copy(); glow(im, (840, 330), 90, (255, 236, 150))
    s = 1 + 0.04 * math.sin(t * 3)
    text_block(im, "天空为什么\n是蓝色的？", 640, int(120 * s), alpha=fade(t))
    text_block(im, "答案藏在空气里", 1000, 60, fill=GOLD, alpha=fade(t, 0.8))
    return im

def s_white(t):
    im = SPACE.copy(); d = ImageDraw.Draw(im); sx, sy = 150, 1000
    glow(im, (sx, sy), 85, (255, 236, 150))
    split = 430; grow = min(1.0, t / 1.6)
    x_end = sx + (W - sx) * grow
    d.line([(sx + 80, sy), (min(x_end, split), sy)], fill=WHITE, width=26)
    if x_end > split:
        for i, c in enumerate(RAINBOW):
            ang = (i - 3) * 0.07; L = x_end - split
            d.line([(split, sy), (split + L, sy + math.tan(ang) * L)], fill=c, width=12)
    text_block(im, "① 阳光 = 所有颜色", 260, 76, fill=GOLD, alpha=fade(t))
    text_block(im, "阳光看起来是白色的，\n其实混合了所有颜色的光。", 1400, 58, alpha=fade(t, 1.2))
    return im

def s_scatter(t):
    im = SPACE.copy(); d = ImageDraw.Draw(im)
    for x, y in MOLS: d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(120, 130, 160)); d.ellipse([x - 6, y - 10, x + 2, y - 4], fill=(180, 190, 215))
    rng = random.Random(3)
    for k in range(14):                       # red: goes straight through
        y = 720 + k * 42; x = (t * 520 + k * 97) % (W + 200) - 100
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=RED)
    for k in range(18):                       # blue: hits a molecule, flies off in a new direction
        y0 = 730 + (k * 37) % 560; hit = 330 + rng.randint(0, 520); ang = rng.uniform(0, 2 * math.pi)
        p = (t * 520 + k * 113) % 1400 - 100
        if p < hit: x, y = p, y0
        else: r = p - hit; x, y = hit + math.cos(ang) * r, y0 + math.sin(ang) * r
        if 640 < y < 1340: d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=BLUE)
    d.text((70, 610), "● 红光", font=FZ(44), fill=RED); d.text((300, 610), "● 蓝光", font=FZ(44), fill=BLUE)
    text_block(im, "② 空气把蓝光“弹”开", 260, 76, fill=GOLD, alpha=fade(t))
    text_block(im, "空气分子会把光散射开。\n波长越短，散射越强——\n蓝光被散射得比红光多得多。", 1400, 56, alpha=fade(t, 0.8))
    return im

def s_eye(t):
    im = SKY.copy(); d = ImageDraw.Draw(im); ex, ey = 540, 1230
    d.ellipse([-300, 1250, W + 300, 1900], fill=(70, 160, 90))
    pts = [(ex + 360 * math.cos(a), ey - 40 - 560 * math.sin(a)) for a in [i * math.pi / 8 for i in range(1, 8)]]
    for i, (px, py) in enumerate(pts):
        k = min(1.0, max(0.0, (t - i * 0.15) / 1.2)); qx, qy = px + (ex - px) * k * 0.85, py + (ey - py) * k * 0.85
        d.line([(px, py), (qx, qy)], fill=(20, 70, 200), width=10); d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=(20, 70, 200))
    d.ellipse([ex - 110, ey - 55, ex + 110, ey + 55], fill=WHITE, outline=INK, width=6)
    d.ellipse([ex - 40, ey - 40, ex + 40, ey + 40], fill=(60, 110, 200)); d.ellipse([ex - 17, ey - 17, ex + 17, ey + 17], fill=INK)
    text_block(im, "③ 蓝光来自四面八方", 260, 76, fill=GOLD, alpha=fade(t))
    text_block(im, "被散射的蓝光从天空的每个方向\n进入眼睛，所以整片天空都是蓝的。", 1400, 52, alpha=fade(t, 0.8))
    return im

def arrow(d, p0, p1, col, w=10, k=1.0):
    x0, y0 = p0; x1, y1 = x0 + (p1[0] - x0) * k, y0 + (p1[1] - y0) * k
    d.line([(x0, y0), (x1, y1)], fill=col, width=w)
    if k >= 1:
        ang = math.atan2(y1 - y0, x1 - x0)
        for s_ in (2.6, -2.6): d.line([(x1, y1), (x1 + 34 * math.cos(ang + s_), y1 + 34 * math.sin(ang + s_))], fill=col, width=w)

def s_sunset(t):
    im = DUSK.copy(); glow(im, (130, 900), 70, (255, 130, 70))
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(band).rectangle([0, 860, W, 1180], fill=(255, 255, 255, 60)); im.paste(band, (0, 0), band)
    d = ImageDraw.Draw(im); d.rectangle([0, 1180, W, 1340], fill=(30, 25, 60))
    d.text((W - 40, 875), "空气层", font=FZ(40), fill=WHITE, anchor="ra")
    px, py = 820, 1180
    d.ellipse([px - 22, py - 70, px + 22, py - 26], fill=INK); d.line([(px, py - 26), (px, py)], fill=INK, width=12)
    arrow(d, (px, 620), (px, py - 80), WHITE, k=min(1, t / 1.0))
    d.text((px - 30, 640), "中午：路短", font=FZ(46), fill=WHITE, anchor="ra")
    arrow(d, (200, 880), (px - 40, py - 60), GOLD, k=min(1, max(0, (t - 1.0) / 1.3)))
    if t > 1.0: d.text((60, 640), "傍晚：路长", font=FZ(46), fill=GOLD)
    text_block(im, "那日落为什么是红的？", 260, 76, fill=GOLD, alpha=fade(t))
    text_block(im, "傍晚的阳光要走更长的路，\n蓝光在路上被散射掉，\n剩下的多是红光和橙光。", 1400, 56, alpha=fade(t, 0.8))
    return im

def s_end(t):
    im = SKY.copy(); glow(im, (840, 330), 90, (255, 236, 150))
    text_block(im, "这就叫\n“瑞利散射”", 620, 110, alpha=fade(t))
    text_block(im, "你还想知道哪个“为什么”？\n留言告诉我", 1060, 56, fill=GOLD, alpha=fade(t, 0.8))
    return im

SCENES = [(s_hook, 3.5), (s_white, 4.5), (s_scatter, 5.5), (s_eye, 4.5), (s_sunset, 5.0), (s_end, 3.5)]

def render():
    os.makedirs(OUT, exist_ok=True); total = sum(d for _, d in SCENES)
    tmp = tempfile.mkdtemp(); wav = os.path.join(tmp, "m.wav"); make_music("clean", total + 0.5, wav)
    import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe(); out = f"{OUT}/zh-test-sky.mp4"
    p = subprocess.Popen([ff, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-filter_complex", "[0:v]format=yuv420p[v];[1:a]volume=0.6,afade=t=out:st=%.2f:d=1[a]" % (total - 1),
                          "-map", "[v]", "-map", "[a]", "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                          "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fn, dur in SCENES:
        for i in range(int(dur * FPS)): p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: sys.exit("ffmpeg failed")
    print(f"wrote {out} ({total:.1f}s, {os.path.getsize(out)/1e6:.1f} MB)")

if __name__ == "__main__":
    if "--stills" in sys.argv:
        pv = "/tmp/claude-0/s/393259524126/scratchpad/zh"; os.makedirs(pv, exist_ok=True)
        g = Image.new("RGB", (360 * 6, 640))
        for i, (fn, dur) in enumerate(SCENES): g.paste(fn(dur * 0.8).resize((360, 640)), (i * 360, 0))
        g.save(f"{pv}/grid.png"); print(f"{pv}/grid.png")
    else:
        render()
