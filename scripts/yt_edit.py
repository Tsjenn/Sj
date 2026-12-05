#!/usr/bin/env python3.13
"""Turn one raw iPad screen recording into the week's long video and Shorts.

    # long video: cut silences longer than 1.5 s, level the audio
    python3.13 scripts/yt_edit.py long  RAW.mov  dist/youtube/ep01-final.mp4

    # a Short: a time range from the FINISHED long video, with the hook on screen
    python3.13 scripts/yt_edit.py short dist/youtube/ep01-final.mp4 dist/youtube/ep01-short1.mp4 \
        --start 5:30 --end 6:00 --hook "This total is wrong. Can you see why?"

Long: silences are found with ffmpeg's silencedetect and cut out of picture
and sound together (cutting only the audio would put them out of sync),
then loudness is levelled to YouTube's usual target with loudnorm.
Short: the landscape or portrait recording is scaled to the full 1080 px
width and centred on a 1080x1920 navy ground, with the hook in the top
band and nothing in the bottom band TikTok/Shorts controls cover.
"""
import argparse, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

def ff():
    try:
        import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"

def secs(t):
    if ":" not in str(t): return float(t)
    parts = [float(p) for p in str(t).split(":")]
    return sum(p * 60 ** i for i, p in enumerate(reversed(parts)))

def duration(path):
    err = subprocess.run([ff(), "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])

def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode: sys.exit("ffmpeg failed:\n" + r.stderr[-1500:])

def long_edit(src, out, min_silence=1.5, keep_pad=0.25, noise="-35dB"):
    err = subprocess.run([ff(), "-i", src, "-af", f"silencedetect=noise={noise}:d={min_silence}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    total = duration(src)
    keep, t = [], 0.0
    for s, e in zip(starts, ends + [total] * (len(starts) - len(ends))):
        a, b = t, s + keep_pad
        if b - a > 0.05: keep.append((a, b))
        t = max(t, e - keep_pad)
    if total - t > 0.05: keep.append((t, total))
    if not keep: keep = [(0, total)]
    parts = []
    for i, (a, b) in enumerate(keep):
        parts.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]")
    cat = "".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[v][a0]"
    fc = ";".join(parts) + ";" + cat + ";[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    run([ff(), "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
    cut = total - sum(b - a for a, b in keep)
    print(f"wrote {out}: {duration(out):.1f}s (was {total:.1f}s, cut {cut:.1f}s of silence in {len(keep)-1} places)")

def hook_png(text, path, W=1080, H=1920):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 68)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > W - 140 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    y = 230
    for ln in lines:
        d.text((W / 2, y), ln, font=f, fill=(245, 247, 250), anchor="ma", stroke_width=5, stroke_fill=(6, 12, 24))
        y += 84
    im.save(path)

def short_edit(src, out, start, end, hook):
    a, b = secs(start), secs(end)
    if b - a > 60: sys.exit("A Short must be 60 seconds or less; this range is %.1fs" % (b - a))
    tmp = tempfile.mkdtemp(); png = os.path.join(tmp, "hook.png"); hook_png(hook, png)
    fc = ("color=c=0x0E1B30:s=1080x1920:d=%.3f[bg];" % (b - a) +
          "[0:v]trim=%.3f:%.3f,setpts=PTS-STARTPTS,scale=1080:-2[v];" % (a, b) +
          "[bg][v]overlay=(W-w)/2:(H-h)/2:shortest=1[bv];" +
          "[bv][1:v]overlay=0:0,format=yuv420p[out];" +
          "[0:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS[aout]" % (a, b))
    run([ff(), "-v", "error", "-y", "-i", src, "-loop", "1", "-i", png, "-filter_complex", fc,
         "-map", "[out]", "-map", "[aout]", "-t", "%.3f" % (b - a), "-r", "30",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
         "-movflags", "+faststart", out])
    print(f"wrote {out}: {duration(out):.1f}s at 1080x1920")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("long"); l.add_argument("src"); l.add_argument("out"); l.add_argument("--min-silence", type=float, default=1.5)
    s = sub.add_parser("short"); s.add_argument("src"); s.add_argument("out")
    s.add_argument("--start", required=True); s.add_argument("--end", required=True); s.add_argument("--hook", required=True)
    a = ap.parse_args()
    if a.cmd == "long": long_edit(a.src, a.out, a.min_silence)
    else: short_edit(a.src, a.out, a.start, a.end, a.hook)
