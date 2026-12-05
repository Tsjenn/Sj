#!/usr/bin/env python3.13
"""Render the silent, captioned cut of SJ Catalyst episode 1 from real inputs.

    python3.13 scripts/yt_ep01_render.py            # full video + Shorts + SRT
    python3.13 scripts/yt_ep01_render.py --preview  # a few stills only

Inputs (nothing is invented):
  dist/youtube/ep01-meridian-sales-register.xlsx       the demo file
  marketing/youtube/ep01/answer-round1.md, -round2.md  the AI's answers, word for word
Outputs in dist/youtube/: ep01-silent.mp4, ep01-silent.srt, ep01-short-{1,2,4}.mp4

Every screen is drawn with Pillow (no screen capture), so the chat panel is a
plain panel labelled with what was actually tested, not a copy of any product.
"""
import os, re, subprocess, sys, tempfile, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(__file__))
from book_clips import music as make_music

W, H, FPS = 1920, 1080, 30
NAVY = (14, 27, 48); NAVY2 = (24, 44, 76); WHITE = (245, 247, 250); MUTED = (150, 165, 190)
INK = (30, 35, 45); GRID = (214, 219, 228); HEAD = (31, 58, 95)
RED = (229, 62, 62); GREEN = (46, 170, 110); AMBER = (245, 176, 65); YEL = (255, 243, 196)
D = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(D + name, size)
SANS, BOLD, MONO, MONOB = "DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "DejaVuSansMono.ttf", "DejaVuSansMono-Bold.ttf"
XLSX = "dist/youtube/ep01-meridian-sales-register.xlsx"
OUT = "dist/youtube"

# ------------------------------------------------------------------ data
wf = load_workbook(XLSX)["Sales Register"]; wv = load_workbook(XLSX, data_only=True)["Sales Register"]
def shown(r, c):
    v = wv.cell(r, c).value
    if v is None: return ""
    if isinstance(v, (int, float)) and c >= 4: return f"{v:,.2f}"
    return str(v)
def formula(coord):
    v = wf[coord].value
    return v if isinstance(v, str) and v.startswith("=") else (f"{v:,.2f}" if isinstance(v, (int, float)) else str(v))

# ------------------------------------------------------------------ drawing helpers
def ground():
    im = Image.new("RGB", (W, H), NAVY); g = Image.new("RGB", (W, H), NAVY)
    ImageDraw.Draw(g).ellipse([W * .5, -H * .5, W * 1.4, H * 1.2], fill=NAVY2)
    return Image.blend(im, g.filter(ImageFilter.GaussianBlur(240)), .9)

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines

def caption(im, text):
    if not text: return im
    im = im.copy(); d = ImageDraw.Draw(im); f = F(BOLD, 40)
    lines = wrap(d, text, f, W - 260); h = 40 + 54 * len(lines)
    ov = Image.new("RGBA", (W, h), (6, 12, 24, 220)); im.paste(ov, (0, H - h), ov)
    y = H - h + 20
    for ln in lines: d.text((W // 2, y), ln, font=f, fill=WHITE, anchor="ma"); y += 54
    return im

def card(lines, sub=None, accent=WHITE):
    im = ground(); d = ImageDraw.Draw(im); y = H // 2 - 70 * len(lines) // 2 - (40 if sub else 0)
    for i, ln in enumerate(lines):
        d.text((W // 2, y), ln, font=F(BOLD, 86), fill=accent if i == len(lines) - 1 else WHITE, anchor="ma",
               stroke_width=4, stroke_fill=(6, 12, 24)); y += 110
    if sub: d.text((W // 2, y + 20), sub, font=F(SANS, 40), fill=MUTED, anchor="ma")
    return im

COLW = [150, 170, 260, 200, 200, 200]; COLX = [0]
for w_ in COLW: COLX.append(COLX[-1] + w_)
def sheet(sel=None, rows_hl=None, cells_hl=None, blur=False):
    """The register as a spreadsheet window. sel: cell shown in the formula bar."""
    tw = COLX[-1] + 70; rh = 29; top = 66; nrows = 27
    im = Image.new("RGB", (tw, top + rh * nrows + 10), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, tw, 56], fill=(242, 244, 247)); d.line([(0, 56), (tw, 56)], fill=GRID, width=2)
    if sel:
        d.text((16, 14), sel, font=F(MONOB, 24), fill=INK); d.text((110, 14), "fx", font=F(SANS, 24), fill=MUTED)
        d.text((160, 14), formula(sel), font=F(MONO, 24), fill=INK)
    letters = "ABCDEF"
    for r in range(1, nrows + 1):
        y = top + rh * (r - 1)
        d.rectangle([0, y, 64, y + rh], fill=(242, 244, 247)); d.text((32, y + 5), str(r), font=F(SANS, 17), fill=MUTED, anchor="ma")
        if rows_hl and r in rows_hl: d.rectangle([66, y + 1, tw, y + rh - 1], fill=YEL)
        for c in range(1, 7):
            x = 66 + COLX[c - 1]
            coord = f"{letters[c-1]}{r}"
            if cells_hl and coord in cells_hl: d.rectangle([x + 1, y + 1, x + COLW[c - 1] - 1, y + rh - 1], fill=YEL)
            v = wf.cell(r, c).value
            if r == 4:
                d.rectangle([x, y, x + COLW[c - 1], y + rh], fill=HEAD)
                d.text((x + 10, y + 5), str(v or ""), font=F(BOLD, 17), fill=WHITE)
            else:
                t = shown(r, c); fnt = F(MONOB if r == 27 else (BOLD if r == 1 else MONO), 17 if r != 1 else 21)
                if c >= 4 and r > 4 and t: d.text((x + COLW[c - 1] - 10, y + 5), t, font=fnt, fill=INK, anchor="ra")
                else: d.text((x + 10, y + 5), t, font=fnt, fill=INK if r != 2 else MUTED)
            d.rectangle([x, y, x + COLW[c - 1], y + rh], outline=GRID)
    for coord, col in (cells_hl or {}).items():
        c = letters.index(coord[0]); r = int(coord[1:]); x = 66 + COLX[c]; y = top + rh * (r - 1)
        d.rectangle([x - 2, y - 2, x + COLW[c] + 2, y + rh + 2], outline=col, width=5)
    if blur: im = im.filter(ImageFilter.GaussianBlur(9))
    return im

def on_ground(panel, y=40):
    im = ground(); x = (W - panel.width) // 2
    sh = Image.new("RGBA", (panel.width + 120, panel.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([60, 74, 60 + panel.width, 74 + panel.height], radius=14, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(26)); im.paste(sh, (x - 60, y - 60), sh)
    im.paste(panel, (x, y)); return im

# ---- answer text (markdown-lite: **bold**, `code`, tables, bullets) rendered to a tall image
def render_answer(md, width):
    pad = 40; inner = width - 2 * pad
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10))); out = []
    for raw in md.strip("\n").split("\n"):
        line = raw.rstrip()
        if not line: out.append(("gap", None)); continue
        if line.startswith("|"):
            if re.match(r"^\|[-| ]+\|$", line): continue
            out.append(("table", line.replace("**", "").replace("`", ""))); continue
        bullet = line.startswith("- ")
        text = line[2:] if bullet else line
        segs = re.split(r"(\*\*[^*]+\*\*)", text)
        words = []
        for s in segs:
            b = s.startswith("**")
            for w_ in s.strip("*").replace("`", "").split(" "):
                if w_: words.append((w_, b))
        # wrap with mixed fonts
        rows, cur, curw = [], [], 0
        indent = 34 if bullet else 0
        for w_, b in words:
            fw = probe.textlength(w_ + " ", font=F(BOLD if b else SANS, 27))
            if curw + fw > inner - indent and cur: rows.append(cur); cur, curw = [], 0
            cur.append((w_, b)); curw += fw
        if cur: rows.append(cur)
        for i, rw in enumerate(rows): out.append(("text", (rw, indent, bullet and i == 0)))
    h = pad * 2 + sum(18 if k == "gap" else 40 for k, _ in out)
    im = Image.new("RGB", (width, h), (255, 255, 255)); d = ImageDraw.Draw(im); y = pad
    for kind, val in out:
        if kind == "gap": y += 18; continue
        if kind == "table":
            d.text((pad, y), val, font=F(MONO, 22), fill=INK); y += 40; continue
        rw, indent, first = val; x = pad + indent
        if first: d.text((pad + 8, y), "•", font=F(BOLD, 27), fill=INK)
        for w_, b in rw:
            fnt = F(BOLD if b else SANS, 27); d.text((x, y), w_, font=fnt, fill=INK); x += d.textlength(w_ + " ", font=fnt)
        y += 40
    return im

PW, PH = 1500, 900
def chat(prompt_typed, answer_img=None, scroll=0, label="Round"):
    p = Image.new("RGB", (PW, PH), (250, 251, 253)); d = ImageDraw.Draw(p)
    d.rectangle([0, 0, PW, 64], fill=(236, 239, 244))
    d.text((24, 18), "AI assistant — Claude, reading the uploaded file  ·  answer shown word for word", font=F(SANS, 24), fill=INK)
    d.text((PW - 24, 18), label, font=F(BOLD, 24), fill=MUTED, anchor="ra")
    # user bubble
    f = F(SANS, 26); lines = []
    for para in prompt_typed.split("\n"): lines += wrap(d, para, f, PW - 420) or [""]
    bh = 30 + 36 * len(lines); bx = PW - 40 - (PW - 360)
    d.rounded_rectangle([bx, 90, PW - 40, 90 + bh], radius=18, fill=(225, 235, 250))
    d.text((bx + 20, 98), "Attached: sales-register.xlsx", font=F(SANS, 20), fill=MUTED)
    y = 128
    for ln in lines: d.text((bx + 20, y), ln, font=f, fill=INK); y += 36
    if answer_img is not None:
        top = 90 + bh + 30; avail = PH - top - 20
        crop = answer_img.crop((0, scroll, answer_img.width, min(answer_img.height, scroll + avail)))
        p.paste(crop, (40, top)); d.rectangle([40, top, 40 + answer_img.width, top + crop.height], outline=GRID, width=2)
    return p

# ------------------------------------------------------------------ timeline
P1 = "Check this spreadsheet for errors."
P2 = ("You are reviewing this sales register before it goes to the finance manager. Check three things and nothing else:\n"
      "1. Does every total cover every row of data? Give the cell reference and the exact range it uses.\n"
      "2. Has any cell in a formula column been typed over with a fixed number? List each one with its cell reference.\n"
      "3. Does any invoice number appear more than once?\n"
      "For each problem, give the cell reference and explain why it is a problem. If you are not certain, say so instead of guessing.\n"
      "Do not change the file.")
A1 = render_answer(open("marketing/youtube/ep01/answer-round1.md").read(), PW - 80)
A2 = render_answer(open("marketing/youtube/ep01/answer-round2.md").read(), PW - 80)

frames = []   # (image, seconds, caption)
FRAMES = frames
def add(im, secs, cap=""): frames.append((im, secs, cap))

def build():
    add(on_ground(sheet(blur=True), 30), 0.1)
    add(caption(card(["I hid 3 mistakes", "in this spreadsheet."]), ""), 3.0, "I hid 3 mistakes in this spreadsheet.")
    add(card(["Can AI", "find them?"], accent=AMBER), 2.5, "Can AI find them?")
    s = on_ground(sheet(), 30)
    add(caption(s, "A sales register for a fictional company: 21 invoices, GST at 9%, totals at the bottom."), 5, "A sales register for a fictional company: 21 invoices, GST at 9%, totals at the bottom.")
    add(caption(s, "Pause now if you want to look for the three mistakes yourself."), 5, "Pause now if you want to look for the three mistakes yourself.")
    add(card(["Round 1", "the way most people ask"], accent=AMBER), 2.5, "Round 1: the way most people ask.")
    for i in range(1, len(P1) + 1, 2): add(on_ground(chat(P1[:i] + "▌", label="Round 1"), 60), 0.06)
    add(on_ground(chat(P1, label="Round 1"), 60), 1.0)
    for sc, secs in scrolls(A1, P1):
        add(caption(on_ground(chat(P1, A1, sc, "Round 1"), 60), "Round 1 answer, word for word. Pause to read it in full."), secs, "Round 1 answer, word for word. Pause to read it in full.")
    add(card(["Round 1: all three found,", "with the right cells."], "Plus one it wasn't asked about: the dates are stored as text. True.", GREEN), 6,
        "Round 1: all three found, with the right cells. Plus one it wasn't asked about: the dates are stored as text. That's true.")
    add(card(["Round 2", "the way a reviewer asks"], accent=AMBER), 2.5, "Round 2: the way a reviewer asks.")
    for i in range(1, len(P2) + 1, 6): add(on_ground(chat(P2[:i] + "▌", label="Round 2"), 60), 0.05)
    add(on_ground(chat(P2, label="Round 2"), 60), 1.5)
    for sc, secs in scrolls(A2, P2):
        add(caption(on_ground(chat(P2, A2, sc, "Round 2"), 60), "Round 2 answer, word for word. Pause to read it in full."), secs, "Round 2 answer, word for word. Pause to read it in full.")
    add(card(["Round 2: all three again —", "and it said what it couldn't know."], "Duplicate? \"I can't be certain from the spreadsheet alone.\"", GREEN), 7,
        "Round 2: all three again, and it said what it couldn't know. On the duplicate: I can't be certain from the spreadsheet alone.")
    add(card(["Now I check", "every claim by hand."], accent=AMBER), 2.5, "Now I check every claim by hand.")
    add(caption(on_ground(sheet("D27", rows_hl={25}, cells_hl={"D27": RED}), 30), "Mistake 1: the total is SUM(D5:D24). The data runs to row 25, so INV-1059 isn't counted."), 6.5,
        "Mistake 1: the total is SUM D5 to D24. The data runs to row 25, so invoice 1059 isn't counted.")
    add(caption(on_ground(sheet("A13", rows_hl={12, 13}), 30), "Mistake 2: INV-1047 is entered twice. Same customer, same date, same amount."), 6,
        "Mistake 2: invoice 1047 is entered twice. Same customer, same date, same amount.")
    add(caption(on_ground(sheet("F17", cells_hl={"F17": GREEN}), 30), "Every Gross cell is a formula, like F17: =D17+E17."), 4, "Every Gross cell is a formula, like F17.")
    add(caption(on_ground(sheet("F18", cells_hl={"F18": RED}), 30), "Except F18: a typed number, 7,258.00. The formula would give 6,758.00. S$500 too high."), 6.5,
        "Except F18: a typed number, 7,258. The formula would give 6,758. Five hundred dollars too high.")
    add(card(["Why the Net total looked fine:", "−1,675 + 1,890 = only 215 off"], "The missing row and the duplicate nearly cancel. (Gross ends up 734.35 too high.)", AMBER), 7,
        "Why the Net total looked fine: minus 1,675, plus 1,890. Only 215 off. The missing row and the duplicate nearly cancel.")
    add(card(["Both prompts found all three.", "The specific one was more careful."], "Tested: Claude, reading the file with code. Not tested: tools that only see a screenshot.", WHITE), 8,
        "Both prompts found all three. The specific one was more careful about what it didn't know. This tested Claude reading the file with code, not tools that only see a screenshot.")
    add(card(["AI points.", "You check."], accent=GREEN), 3.5, "AI points. You check.")
    st = ground(); d = ImageDraw.Draw(st); d.text((120, 90), "The prompt to steal", font=F(BOLD, 56), fill=AMBER); y = 190
    for para in P2.split("\n"):
        for ln in wrap(d, para, F(MONO, 30), W - 260): d.text((120, y), ln, font=F(MONO, 30), fill=WHITE); y += 44
        y += 8
    d.text((120, y + 20), "Full text in the description.", font=F(SANS, 34), fill=MUTED)
    add(st, 9, "The prompt to steal. Full text in the description.")
    add(card(["SJ Catalyst", "AI on real office work."], "Subscribe for next week: AI writes a monthly report — what did it make up?", GREEN), 7,
        "Subscribe for next week: AI writes a monthly report. What did it make up?")

def scrolls(ans, prompt):
    probe = chat(prompt, ans, 0); f = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    lines = sum(len(wrap(f, para, F(SANS, 26), PW - 420)) or 1 for para in prompt.split("\n"))
    top = 90 + 30 + 36 * lines + 30; avail = PH - top - 20
    travel = max(0, ans.height - avail); steps = max(1, travel // 6)
    out = [(0, 3.0)] + [(min(travel, k * 6), 0.1) for k in range(1, steps + 1)] + [(travel, 3.0)]
    return out

def encode(frames=None, name="ep01-silent", mood="calm", write_srt=True):
    frames = FRAMES if frames is None else frames
    tmp = tempfile.mkdtemp(); lst = []
    t = 0.0; srt = []; last_cap = None; cap_start = 0
    for i, (im, secs, cap) in enumerate(frames):
        p = os.path.join(tmp, f"f{i:05d}.png"); im.save(p, compress_level=1); lst.append((p, secs))
        if cap != last_cap:
            if last_cap: srt.append((cap_start, t, last_cap))
            last_cap, cap_start = cap, t
        t += secs
    if last_cap: srt.append((cap_start, t, last_cap))
    with open(os.path.join(tmp, "list.txt"), "w") as f:
        for p, s in lst: f.write(f"file '{p}'\nduration {s:.3f}\n")
        f.write(f"file '{lst[-1][0]}'\n")
    total = t
    wav = os.path.join(tmp, "music.wav"); make_music(mood, total + 0.5, wav)
    import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe()
    out = f"{OUT}/{name}.mp4"
    r = subprocess.run([ff, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"), "-i", wav,
                        "-filter_complex", "[0:v]fps=30,format=yuv420p[v];[1:a]volume=0.55[a]", "-map", "[v]", "-map", "[a]", "-shortest",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out],
                       capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-1500:])
    def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h:02d}:{m:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    if write_srt:
        with open(f"{OUT}/{name}.srt", "w") as f:
            for n, (a, b, c) in enumerate(srt, 1): f.write(f"{n}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
    print(f"wrote {out} ({total:.1f}s, {os.path.getsize(out)/1e6:.1f} MB)" + (f" and {name}.srt ({len(srt)} captions)" if write_srt else ""))
    return out, srt

# ------------------------------------------------------------------ Shorts (native 1080x1920, cropped so the cells are readable on a phone)
VW, VH = 1080, 1920
def vground():
    im = Image.new("RGB", (VW, VH), NAVY); g = Image.new("RGB", (VW, VH), NAVY)
    ImageDraw.Draw(g).ellipse([-VW * .3, VH * .25, VW * 1.3, VH * .9], fill=NAVY2)
    return Image.blend(im, g.filter(ImageFilter.GaussianBlur(260)), .9)

def crop_sheet(cols, r0, r1, **kw):
    """Formula bar + header row 4 + rows r0..r1, keeping only the listed column letters."""
    full = sheet(**kw); rh, top = 29, 66
    def colspan(L): c = "ABCDEF".index(L); return 66 + COLX[c], 66 + COLX[c + 1] + 1
    pieces = [(0, 66)] + [colspan(L) for L in cols]
    width = sum(b - a for a, b in pieces)
    bar = Image.new("RGB", (width, 58), (242, 244, 247)); bar.paste(full.crop((0, 0, min(width, full.width), 58)), (0, 0))
    def band(y0, y1):
        out = Image.new("RGB", (width, y1 - y0), (255, 255, 255)); x = 0
        for a, b in pieces: out.paste(full.crop((a, y0, b, y1)), (x, 0)); x += b - a
        return out
    head = band(top + rh * 3, top + rh * 4); body = band(top + rh * (r0 - 1), top + rh * r1 + 1)
    im = Image.new("RGB", (width, 58 + 8 + head.height + body.height), (255, 255, 255))
    im.paste(bar, (0, 0)); im.paste(head, (0, 66)); im.paste(body, (0, 66 + head.height))
    return im

def vframe(hook, panel=None, cap="", hook_col=WHITE):
    im = vground(); d = ImageDraw.Draw(im); y = 150
    for ln in wrap(d, hook, F(BOLD, 76), VW - 120):
        d.text((VW // 2, y), ln, font=F(BOLD, 76), fill=hook_col, anchor="ma", stroke_width=4, stroke_fill=(6, 12, 24)); y += 96
    if panel is not None:
        s = (VW - 60) / panel.width; p = panel.resize((VW - 60, int(panel.height * s)), Image.LANCZOS)
        py = max(y + 50, 480); im.paste(p, (30, py)); y = py + p.height
    if cap:
        y = y + 60 if panel is not None else 900
        for ln in wrap(d, cap, F(BOLD, 54), VW - 140):
            d.text((VW // 2, y), ln, font=F(BOLD, 54), fill=WHITE, anchor="ma"); y += 72
    return im

def short1():
    fr = []; c = ["A", "C", "D"]
    fr.append((vframe("This total is wrong. Can you see why?", crop_sheet(c, 17, 27)), 3.5, ""))
    fr.append((vframe("This total is wrong. Can you see why?", crop_sheet(c, 17, 27, sel="D27", cells_hl={"D27": RED}), "The formula: SUM(D5:D24)."), 4, ""))
    fr.append((vframe("This total is wrong. Can you see why?", crop_sheet(c, 17, 27, sel="D27", rows_hl={25}, cells_hl={"D27": RED}), "The data runs to row 25. INV-1059, 1,675.00, isn't counted."), 5, ""))
    fr.append((vframe("No error message. No red cell.", crop_sheet(c, 17, 27, sel="D27"), "It looks fine. That's the problem."), 4, ""))
    fr.append((vframe("So — still think this total is right?", crop_sheet(c, 17, 27), "", AMBER), 3, ""))
    return fr

def short2():
    fr = []; c = ["D", "E", "F"]; hk = "S$500 is hiding in this cell."
    fr.append((vframe(hk, crop_sheet(c, 13, 22, cells_hl={"F18": AMBER})), 3.5, ""))
    fr.append((vframe(hk, crop_sheet(c, 13, 22, sel="F17", cells_hl={"F17": GREEN}), "Every Gross cell is a formula: =D17+E17"), 4.5, ""))
    fr.append((vframe(hk, crop_sheet(c, 13, 22, sel="F18", cells_hl={"F18": RED}), "Except F18. Someone typed 7,258.00 over it."), 5, ""))
    fr.append((vframe(hk, crop_sheet(c, 13, 22, sel="F18", cells_hl={"F18": RED}), "The formula would give 6,758.00. S$500 too high."), 5, ""))
    fr.append((vframe("Same font. Same format.", crop_sheet(c, 13, 22, sel="F18", cells_hl={"F18": RED}), "Click the cell. Read the formula bar."), 4, ""))
    fr.append((vframe("Now look at the cell again.", crop_sheet(c, 13, 22, cells_hl={"F18": AMBER}), "", AMBER), 3, ""))
    return fr

def short4():
    fr = []; c = ["A", "C", "D"]; hk = "Two mistakes. The Net total still looked right."
    fr.append((vframe(hk, crop_sheet(c, 11, 27, sel="D27")), 3.5, ""))
    fr.append((vframe("Mistake 1: a row left out", crop_sheet(c, 11, 27, sel="D27", rows_hl={25}, cells_hl={"D27": RED}), "SUM stops at row 24. INV-1059 is missing: −1,675"), 5, ""))
    fr.append((vframe("Mistake 2: an invoice twice", crop_sheet(c, 11, 27, sel="A13", rows_hl={12, 13}), "INV-1047 is in rows 12 and 13: +1,890"), 5, ""))
    fr.append((vframe("−1,675 + 1,890 = only 215 off", None, "On a total of 52,210, nobody notices 215. The two mistakes nearly cancel.", AMBER), 5.5, ""))
    fr.append((vframe("Which is why two mistakes still looked right.", crop_sheet(c, 11, 27, sel="D27"), "", AMBER), 3, ""))
    return fr

if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        pv = "/tmp/claude-0/s/393259524126/scratchpad/ep01-preview"; os.makedirs(pv, exist_ok=True)
        picks = [1, 3, 5, len(frames) // 3, len(frames) // 2, len(frames) - 10, len(frames) - 6, len(frames) - 3]
        for k in picks: frames[k][0].resize((960, 540)).save(f"{pv}/p{k:05d}.png")
        print("frames:", len(frames), "seconds:", round(sum(s for _, s, _ in frames), 1), "previews:", sorted(os.listdir(pv)))
    elif "--shorts-preview" in sys.argv:
        pv = "/tmp/claude-0/s/393259524126/scratchpad/shorts-preview"; os.makedirs(pv, exist_ok=True)
        for n, fn in (("1", short1), ("2", short2), ("4", short4)):
            for k, (im, _, _) in enumerate(fn()): im.resize((360, 640)).save(f"{pv}/s{n}-{k}.png")
        print(sorted(os.listdir(pv)))
    else:
        if "--shorts-only" not in sys.argv: encode()
        for n, fn in (("1", short1), ("2", short2), ("4", short4)): encode(fn(), f"ep01-short-{n}", "calm", False)
