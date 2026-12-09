"""Turn a post's infographic into a narrated YouTube Short (1080x1920 MP4).

Usage:
    python3 tools/short/make_short.py posts/<folder>

Reads posts/<folder>/image.png, image.html and short.json; writes posts/<folder>/video.mp4.

short.json:
{
  "kicker": "PhD in Germany",                 # small red line above the brand name
  "scenes": [
    {"selector": "FULL", "caption": "...", "voice": "..."},
    {"selector": ".top", "caption": "...", "voice": "..."},
    {"selector": ".grid > .card:nth-child(1)", "caption": "...", "voice": "..."},
    {"box": [x0, y0, x1, y1], "caption": "...", "voice": "..."},   # PNG pixels, optional
    {"selector": "FULL", "caption": "...", "voice": "..."}
  ]
}

Each scene: the camera moves to that part of the image, dims the rest, shows the caption
and plays the voice line. Wide sections pan left to right. The voice is Kokoro af_bella
(voice D), the music is a soft piano track generated here. Everything is free and offline,
except a one-time download of the voice model from GitHub (cached in ~/.cache/kokoro).
Prints the length; keep it under 60 seconds.
"""
import json
import subprocess
import sys
import textwrap
import urllib.request
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "tools" / "fonts"
CACHE = Path.home() / ".cache" / "kokoro"
MODEL_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOICE, LANG, SPEED = "af_bella", "en-us", 1.05

W, H, FPS = 1080, 1920, 30
BG, RED, INK = (250, 248, 244), (192, 57, 43), (28, 24, 22)
VY0, VY1 = 300, 1600
VW, VH = W, VY1 - VY0
ASP = VW / VH
PAD = 1400
TRANS, LEAD, TAIL = 0.8, 0.25, 0.45
PANW = 1250


# ---------------------------------------------------------------- boxes from the HTML
def boxes_from_html(html, selectors):
    from playwright.sync_api import sync_playwright
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1080, "height": 1080}, device_scale_factor=2)
        page.goto(html.resolve().as_uri())
        page.wait_for_timeout(300)
        page.evaluate("document.fonts.ready")
        for s in selectors:
            r = page.evaluate(
                "(s) => { const e = document.querySelector(s); if (!e) return null;"
                " const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; }", s)
            if r is None:
                sys.exit(f"selector not found in image.html: {s}")
            out[s] = tuple(v * 2 for v in r)
        b.close()
    return out


# ---------------------------------------------------------------- voice
def tts_model():
    CACHE.mkdir(parents=True, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        if not (CACHE / f).exists() or (CACHE / f).stat().st_size < 1_000_000:
            print("downloading", f)
            urllib.request.urlretrieve(MODEL_URL + f, CACHE / f)
    from kokoro_onnx import Kokoro
    return Kokoro(str(CACHE / "kokoro-v1.0.onnx"), str(CACHE / "voices-v1.0.bin"))


def make_voice(lines, out_wav):
    k = tts_model()
    clips, durs, sr = [], [], 24000
    for ln in lines:
        a, sr = k.create(ln, voice=VOICE, speed=SPEED, lang=LANG)
        clips.append(a)
        durs.append(LEAD + len(a) / sr + TAIL)
    parts = []
    for i, a in enumerate(clips):
        seg = np.zeros(int(durs[i] * sr), dtype=np.float32)
        st = int(LEAD * sr)
        seg[st:st + len(a)] = a
        parts.append(seg)
        if i < len(clips) - 1:
            parts.append(np.zeros(int(TRANS * sr), dtype=np.float32))
    sf.write(out_wav, np.concatenate(parts), sr)
    return durs


# ---------------------------------------------------------------- music
def make_music(dur, out_wav, seed=3):
    SR = 44100
    beat = 60 / 72

    def nf(n):
        return 440 * 2 ** ((n - 69) / 12)

    def piano(f, d, vel):
        t = np.arange(int(d * SR)) / SR
        env = np.exp(-t * 2.2) * (1 - np.exp(-t * 200))
        w = sum(a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * h * 0.6)
                for h, a in [(1, 1), (2, .45), (3, .18), (4, .08)])
        return vel * env * w

    def pad(fs, d):
        t = np.arange(int(d * SR)) / SR
        env = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.2)
        return env * sum(np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 1.003 * t) for f in fs) / len(fs)

    chords = [[48, 55, 59, 64, 67], [45, 52, 55, 60, 64], [41, 48, 52, 57, 60], [43, 50, 55, 59, 64]]
    bar = 4 * beat
    total = int(dur * SR) + SR * 4
    mix = np.zeros(total)
    rng = np.random.default_rng(seed)
    t0, ci = 0.0, 0

    def add(sig, start):
        s = int(start * SR)
        e = min(total, s + len(sig))
        if e > s:
            mix[s:e] += sig[:e - s]

    while t0 < dur + 2:
        ch = chords[ci % 4]
        add(pad([nf(n) for n in ch[1:]], bar * 1.05) * 0.12, t0)
        add(piano(nf(ch[0] - 12), bar, .35), t0)
        for k, idx in enumerate([1, 2, 3, 4, 3, 2, 1, 4]):
            add(piano(nf(ch[idx] + 12), 2.5, .22 * rng.uniform(.8, 1)), t0 + k * beat / 2 + rng.uniform(0, .015))
        t0 += bar
        ci += 1
    mix = mix[:int(dur * SR)]
    fade = int(2 * SR)
    mix[:fade] *= np.linspace(0, 1, fade)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix /= np.abs(mix).max() * 1.1
    sf.write(out_wav, np.stack([mix, mix], 1), SR)


# ---------------------------------------------------------------- camera
def ease(t):
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def render_video(png, scenes, out_mp4, kicker):
    src = Image.open(png).convert("RGB")
    S = src.size[0]
    big = Image.new("RGB", (S + 2 * PAD, src.size[1] + 2 * PAD), BG)
    big.paste(src, (PAD, PAD))
    FULL = (0, 0, S, src.size[1])

    def is_wide(b):
        return b != FULL and (b[2] - b[0]) > 1500

    def cam(b):
        x0, y0, x1, y1 = b[0] - 40, b[1] - 40, b[2] + 40, b[3] + 40
        w = max(x1 - x0, (y1 - y0) * ASP)
        h = w / ASP
        return ((x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - h / 2, w, h)

    def cam_pan(b, k):
        w = PANW
        h = w / ASP
        cy = (b[1] + b[3]) / 2
        left, right = b[0] - 40, b[2] + 40 - w
        top = min(max(cy - h / 2, -60), src.size[1] + 60 - h)
        return (left + (right - left) * k, top, w, h)

    def cam_in(b):
        return cam_pan(b, 0) if is_wide(b) else cam(b)

    def cam_out(b):
        return cam_pan(b, 1) if is_wide(b) else cam(b)

    timeline, t = [], 0.0
    for i, sc in enumerate(scenes):
        timeline.append((t, t + sc["dur"], "hold", i))
        t += sc["dur"]
        if i < len(scenes) - 1:
            timeline.append((t, t + TRANS, "move", i))
            t += TRANS
    total = t

    def state(tt):
        for s, e, kind, i in timeline:
            if s <= tt < e or tt >= total - 1e-9 and e >= total - 1e-9:
                b = scenes[i]["box"]
                if kind == "hold":
                    spot = None if b == FULL else b
                    if is_wide(b):
                        k = ease(min(1, max(0, ((tt - s) / (e - s) - 0.15) / 0.7)))
                        return cam_pan(b, k), spot, i, 1.0
                    return cam(b), spot, i, 1.0
                k = ease((tt - s) / (e - s))
                c = lerp(cam_out(b), cam_in(scenes[i + 1]["box"]), k)
                return c, None, (i if k < 0.5 else i + 1), abs(k - 0.5) * 2
        return cam(FULL), None, len(scenes) - 1, 1.0

    f_brand = ImageFont.truetype(str(FONTS / "PlayfairDisplay-Italic.ttf"), 64)
    f_kick = ImageFont.truetype(str(FONTS / "Inter.ttf"), 30)
    f_cap = ImageFont.truetype(str(FONTS / "Inter.ttf"), 50)
    for f, v in ((f_kick, "Bold"), (f_cap, "SemiBold"), (f_brand, "Bold")):
        try:
            f.set_variation_by_name(v)
        except Exception:
            pass

    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out_mp4],
        stdin=subprocess.PIPE)
    for n in range(int(total * FPS)):
        tt = n / FPS
        (cx, cy, cw, ch), spot, ci, ca = state(tt)
        crop = big.crop((int(cx + PAD), int(cy + PAD), int(cx + PAD + cw), int(cy + PAD + ch))).resize((VW, VH), Image.LANCZOS)
        if spot:
            sc = VW / cw
            box = ((spot[0] - 14 - cx) * sc, (spot[1] - 14 - cy) * sc, (spot[2] + 14 - cx) * sc, (spot[3] + 14 - cy) * sc)
            mask = Image.new("L", crop.size, 150)
            ImageDraw.Draw(mask).rectangle(box, fill=0)
            crop = Image.composite(Image.new("RGB", crop.size, BG), crop, mask)
        fr = Image.new("RGB", (W, H), BG)
        fr.paste(crop, (0, VY0))
        d = ImageDraw.Draw(fr)
        d.text((W / 2, 120), kicker.upper(), font=f_kick, fill=RED, anchor="mm")
        d.text((W / 2, 205), "The Admit Buddy", font=f_brand, fill=INK, anchor="mm")
        d.line((440, 262, 640, 262), fill=RED, width=4)
        lines = textwrap.wrap(scenes[ci]["caption"], 30)
        col = tuple(int(BG[j] + (INK[j] - BG[j]) * ca) for j in range(3))
        y = 1700 - (len(lines) - 1) * 34
        for ln in lines:
            d.text((W / 2, y), ln, font=f_cap, fill=col, anchor="mm")
            y += 68
        d.rectangle((0, H - 14, W, H), fill=(235, 228, 220))
        d.rectangle((0, H - 14, int(W * tt / total), H), fill=RED)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()
    return total


def main(folder):
    folder = Path(folder)
    spec = json.loads((folder / "short.json").read_text())
    scenes = spec["scenes"]
    for sc in scenes:
        for key in ("caption", "voice"):
            if chr(0x2014) in sc[key]:
                sys.exit(f"em dash found in {key}: {sc[key]}")
    sels = [s["selector"] for s in scenes if s.get("selector") and s["selector"] != "FULL"]
    found = boxes_from_html(folder / "image.html", sels) if sels else {}
    png = folder / "image.png"
    size = Image.open(png).size
    for s in scenes:
        if s.get("selector") == "FULL":
            s["box"] = (0, 0, size[0], size[1])
        elif s.get("selector"):
            s["box"] = found[s["selector"]]
        else:
            s["box"] = tuple(s["box"])

    tmp = folder / ".short_tmp"
    tmp.mkdir(exist_ok=True)
    durs = make_voice([s["voice"] for s in scenes], str(tmp / "vo.wav"))
    for s, d in zip(scenes, durs):
        s["dur"] = max(d, 1.2)
    total = render_video(png, scenes, str(tmp / "silent.mp4"), spec.get("kicker", "PhD abroad"))
    make_music(total + 1, str(tmp / "music.wav"))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp / "vo.wav"),
                    "-af", "loudnorm=I=-15:TP=-2,aresample=44100", "-ac", "2", str(tmp / "vo_n.wav")], check=True)
    out = folder / "video.mp4"
    subprocess.run([
        "ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp / "silent.mp4"), "-i", str(tmp / "vo_n.wav"), "-i", str(tmp / "music.wav"),
        "-filter_complex",
        "[1:a]apad,asplit=2[v][sc];[2:a]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=400[md];"
        "[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", "-t", f"{total:.3f}", str(out)], check=True)
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    print(f"OK: wrote {out} ({total:.1f} s)")
    if total > 60:
        print("TOO LONG: over 60 seconds. Shorten the voice lines.")
        sys.exit(3)


if __name__ == "__main__":
    main(sys.argv[1])
