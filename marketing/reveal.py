"""REVEAL format (new 2026-12-19): one or more whole boards from first shot to the last pixel, with a live
"N pixels left" counter + progress bar, payoff-first cold open, no logo ident, no end card, loops back on itself.
Why (references.md 12-19): before->after reveals (Colorever, Anijam "reveal on the cut"), payoff in the first 2 s
(Trapster/pressforplay), countdown to 0 keeps people watching to the end; 16-30 s holds 45% of puzzle creatives (Foxdata);
our own data: clear = lowest IG skip (58-65%), avg watch only 1.4-4 s on 7-8 s clips; YouTube 0 views on 7-8 s shorts.
  python3 reveal.py <rec_dir> <out.mp4> <target_seconds> "<hook>" [n_boards] [seed]
"""
import sys, os, json, random, subprocess, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cut
W, H, TOP, GW, GH, GX, SR, FONT = cut.W, cut.H, cut.TOP, cut.GW, cut.GH, cut.GX, cut.SR, cut.FONT
BG = (44, 29, 54)

def segments(ev):
    """(t_board, t_clear, depth) for every board that was cleared."""
    out, cur = [], None
    for e in ev:
        if e["k"] == "board": cur = (e["t"], e["v"])
        elif e["k"] == "clear" and cur and e["v"] == cur[1]: out.append((cur[0] + 1.2, e["t"], cur[1])); cur = None
    return [s for s in out if 5 < s[1] - s[0] < 40]

def left_at(samples, t):
    i = np.searchsorted(samples[:, 0], t); i = min(max(i, 0), len(samples) - 1); return int(samples[i, 1])

def band_frame(hook, left, total, cleared, f_hook, f_num, f_small):
    im = Image.new("RGB", (W, TOP), BG); d = ImageDraw.Draw(im)
    d.text(((W - d.textlength(hook, font=f_hook)) / 2, 6), hook, font=f_hook, fill=(255, 255, 255), stroke_width=5, stroke_fill=(20, 10, 26))
    txt = "CLEAR!" if cleared else f"{left} pixel{'' if left == 1 else 's'} left"
    col = (120, 255, 140) if cleared else (255, 210, 63)
    d.text(((W - d.textlength(txt, font=f_num)) / 2, 72), txt, font=f_num, fill=col, stroke_width=5, stroke_fill=(20, 10, 26))
    frac = 1 if cleared else max(0, min(1, 1 - left / max(1, total)))
    d.rounded_rectangle((90, 176, W - 90, 194), 11, fill=(80, 60, 95)); d.rounded_rectangle((90, 176, 90 + int((W - 180) * frac), 194), 11, fill=col)
    d.text(((W - d.textlength(cut.FOOTER, font=f_small)) / 2, 203), cut.FOOTER, font=f_small, fill=(255, 210, 63), stroke_width=3, stroke_fill=(20, 10, 26))
    return im

def main():
    rec, out, target, hook = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
    nb = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    random.seed(int(sys.argv[6]) if len(sys.argv) > 6 else None)
    ev = json.load(open(os.path.join(rec, "events.json")))["ev"]
    samples = np.array([[e["t"], e["v"]] for e in ev if e["k"] == "left"])
    segs = segments(ev)
    assert segs, "no cleared board in session"
    if os.environ.get('SEG'): k = int(os.environ['SEG']); segs = segs[k:k + nb]
    elif len(segs) >= nb:   # prefer later (harder, rising rows) boards; consecutive for a continuous story
        k = random.randint(max(0, len(segs) - nb - 2), len(segs) - nb) if len(segs) > nb else 0; segs = segs[k:k + nb]
    tail, cold = 1.0, 0.9
    raw = sum(b - a for a, b, _ in segs)
    speed = max(1.0, raw / max(1, target - cold - tail * len(segs)))
    # output timeline: list of (out_t0, src_t0, src_t1, speed)
    parts, ot = [], 0.0
    last_clear = segs[-1][1]
    parts.append((ot, last_clear - cold, last_clear, 1.0)); ot += cold                       # payoff first
    for a, b, _ in segs:
        parts.append((ot, a, b, speed)); ot += (b - a) / speed
        parts.append((ot, b, b + tail, 1.0)); ot += tail
    dur = ot
    def src_t(t):
        for o, a, b, s in parts:
            if t < o + (b - a) / s + 1e-6: return a + (t - o) * s
        return parts[-1][2]
    # audio: soundtrack with events remapped onto the output timeline
    mev = []
    for o, a, b, s in parts:
        for e in ev:
            if a <= e["t"] < b and e["k"] in ("p", "clear", "board", "legendary"): mev.append({**e, "t": o + (e["t"] - a) / s})
    audio = cut.soundtrack(mev, dur)[: int(dur * SR)]
    tmp = tempfile.mkdtemp(); aw = os.path.join(tmp, "a.wav")
    with wave.open(aw, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((audio * 32767).astype(np.int16).tobytes())
    # band video (counter + bar)
    f_hook = ImageFont.truetype(FONT, 64); f_num = ImageFont.truetype(FONT, 72); f_small = ImageFont.truetype(FONT, 34)
    while d_len(hook, f_hook) > W * .92: f_hook = ImageFont.truetype(FONT, f_hook.size - 4)
    seg_total = {}
    for o, a, b, s in parts:
        if s != 1.0 or b - a > tail + .01: seg_total[o] = max(left_at(samples, a), left_at(samples, a + .3))
    band = os.path.join(tmp, "band.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{TOP}", "-r", "30", "-i", "-",
                           "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", band], stdin=subprocess.PIPE)
    nfr = int(dur * 30); total = list(seg_total.values())[0] if seg_total else 100
    for i in range(nfr):
        t = i / 30; st = src_t(t)
        for o, a, b, s in parts:
            if o in seg_total and t >= o: total = seg_total[o]
        lf = left_at(samples, st)
        cleared = any(abs(st - c) < 1e-3 or (c <= st <= c + tail + .05) for _, c, _ in segs) or t < cold and lf == 0
        pr.stdin.write(band_frame(hook, 0 if cleared else lf, total, cleared, f_hook, f_num, f_small).tobytes())
    pr.stdin.close(); pr.wait()
    # game video: concat parts
    fit = f"fps=30,scale={GW}:{GH}:flags=lanczos,pad={W}:{H}:{GX}:{TOP}:color=0x2c1d36,setsar=1"
    n = len(parts); flt = f"[0:v]split={n}" + "".join(f"[s{i}]" for i in range(n)) + ";"
    for i, (o, a, b, s) in enumerate(parts): flt += f"[s{i}]trim={a:.3f}:{b:.3f},setpts=(PTS-STARTPTS)/{s:.4f},{fit}[p{i}];"
    flt += "".join(f"[p{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[g];[g][1:v]overlay=0:0,format=yuv420p[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(rec, "session.webm"), "-i", band, "-i", aw, "-filter_complex", flt,
                    "-map", "[v]", "-map", "2:a", "-t", f"{dur:.2f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(json.dumps({"out": out, "dur": round(dur, 2), "speed": round(speed, 2), "boards": [s[2] for s in segs]}))

def d_len(t, f): return ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(t, font=f)

if __name__ == "__main__":
    main()
