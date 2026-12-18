"""Turn one recorded session into several DIFFERENT short videos (9:16, 1080x1920), chosen from the game's event log.
  python3 cut.py <rec_dir> <out_dir> [daily_score_text]
Formats (each one only if the session has the moment for it):
  clear     last seconds before a board is wiped (satisfying)        hook e.g. "Wait for the last pixel..."
  combo     the biggest combo streak                                  hook e.g. "70 combo. No mistakes."
  legendary a legendary power offer and the board right after         hook "Legendary power pulled!"
  close     a run lost with very few pixels left                      hook "2 pixels left..."
  fail      a run lost with many pixels left (challenge the viewer)   hook "Lost on board 5. Can you beat it?"
  climb     the whole session as a fast timelapse of the score        hook "Watch the score explode"
  daily     the first seconds of today's shared board                 hook "Today's board. Beat my score."
Sound: generated music + a pop for every real pop in the log (pitch climbs with the combo), board-clear fanfare.
Brand: LANTERNFOLD watermark + 1 s ident at the end (lanternfold.py).
"""
import sys, os, json, random, subprocess, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
W, H, TOP = 1080, 1920, 250; GH = H - TOP; GW = int(GH * 720 / 1280) // 2 * 2; GX = (W - GW) // 2
SR = 48000
HOOKS = {"clear": ["So satisfying.", "So satisfying.", "Wait for the last pixel...", "Watch it all pop.", "The last pixel is the best part."],   # clear has the lowest IG skip (58-65%) of all formats over 12-12..12-16
         "combo": ["{v} combo. No mistakes.", "{v} in a row.", "Can you combo {v}?"],
         "legendary": ["Legendary power pulled!", "This power breaks the game."],
         "close": ["{v} pixel{s} left...", "SO. CLOSE.", "This hurts."],
         "fail": ["One wrong move.", "Board {d}. Game over.", "Lost on board {d}. Can you beat it?", "Board {d} ended my run. Your turn.", "Don't let the rows reach the top."],   # 12-17 data: same hook "The rows got me on board N." 3x -> IG 339 -> 76 -> 99 views, skip 65% -> 86-88% (fatigue): rotate new hooks
         "climb": ["Watch the score explode", "0 to {score} in one run"],
         "daily": ["Today's board. Can you beat it?", "Everyone gets this board today."],
         "quiz": ["Which blob goes first?", "Your move. Which one first?", "Only 1 order works. Which first?"]}

def run(a): subprocess.run(a, check=True)

FOOTER = "free game · ranta46.github.io/paintparade"   # 12-18: IG avg watch 1.4-4 s on 7-8 s clips -> almost nobody sees the end card; ~3,000 views gave 2 players. Address now on screen from frame 1.

def text_png(path, lines, size, color=(255, 255, 255), footer=None):
    im = Image.new("RGBA", (W, TOP), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, size)
    band = TOP - (52 if footer else 0)
    while max(d.textlength(t, font=f) for t in lines) > W * .9 and size > 40: size -= 4; f = ImageFont.truetype(FONT, size)
    while footer and len(lines) * size * 1.15 > band - 8 and size > 40: size -= 4; f = ImageFont.truetype(FONT, size)
    if footer:
        ff = ImageFont.truetype(FONT, 40); fw = d.textlength(footer, font=ff)
        d.text(((W - fw) / 2, TOP - 50), footer, font=ff, fill=(255, 210, 63), stroke_width=4, stroke_fill=(20, 10, 26))
    y = (band - len(lines) * size * 1.15) / 2
    for t in lines:
        d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=color, stroke_width=max(4, size // 12), stroke_fill=(20, 10, 26)); y += size * 1.15
    im.save(path)

def split(s):
    w = s.split()
    if len(s) < 22: return [s]
    k = (len(w) + 1) // 2; return [" ".join(w[:k]), " ".join(w[k:])]

def tone(f, d, v, kind="tri"):
    t = np.arange(int(d * SR)) / SR
    w = (2 / np.pi) * np.arcsin(np.sin(2 * np.pi * f * t)) if kind == "tri" else np.sin(2 * np.pi * f * t)
    return v * w * np.exp(-t / (d / 3))

def soundtrack(events, dur):
    a = np.zeros(int((dur + 2) * SR))
    def add(x, t):
        i = int(t * SR); j = min(len(a), i + len(x))
        if 0 <= i < len(a): a[i:j] += x[: j - i]
    chords = [[261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7]]
    beat = 0.42
    for k in range(int(dur / beat) + 1):
        c = chords[(k // 8) % 4]
        if k % 8 == 0: add(tone(c[0] / 2, 0.9, .10), k * beat)
        add(tone(c[k % 3] * 2, .2, .035, "sin"), k * beat)
        if k % 2 == 0: add(np.random.default_rng(k).standard_normal(int(.03 * SR)) * .03 * np.exp(-np.arange(int(.03 * SR)) / 300), k * beat)
    for e in events:
        if e["k"] == "p": add(tone(480 + min(e["v"], 40) * 28, .06, .10), e["t"])
        elif e["k"] == "clear":
            for i, f in enumerate([523, 659, 784, 1047]): add(tone(f, .3, .16), e["t"] + i * .1)
        elif e["k"] == "board": add(tone(440, .18, .10), e["t"])
        elif e["k"] == "legendary":
            for i, f in enumerate([659, 880, 1175]): add(tone(f, .25, .15), e["t"] + i * .1)
    a = a / max(1e-6, np.abs(a).max()) * .85
    return a

def pick_moments(ev, dur, mode):
    m = []
    clears = [e for e in ev if e["k"] == "clear"]
    if clears:   # clear is the best-performing format so far: cut two variants from different boards so the prime slot always has a fresh one
        pool = clears[1:] or clears; picks = random.sample(pool, min(2, len(pool)))
        for i, e in enumerate(sorted(picks, key=lambda e: e["t"])):
            m.append(("clear" if i == 0 else "clear2", max(0, e["t"] - 5), e["t"] + 1.4, {"peak": e["t"]}))   # 12-16: IG avg watch 3.4-3.9 s of ~9.5 s clips -> ~7 s clips (more full views/loops)
    combos = [e for e in ev if e["k"] == "combo"]
    if combos:
        e = max(combos, key=lambda e: e["v"]); m.append(("combo", max(0, e["t"] - 4), e["t"] + 1.4, {"v": e["v"], "peak": e["t"]}))
    leg = [e for e in ev if e["k"] == "legendary"]
    if leg: e = leg[0]; m.append(("legendary", max(0, e["t"] - .6), e["t"] + 5, {"peak": e["t"] + .7}))
    close = [e for e in ev if e["k"] == "lose" and 0 < e["v"] <= 12]
    if close: e = close[0]; m.append(("close", max(0, e["t"] - 6), e["t"] + 2.2, {"v": e["v"], "s": "" if e["v"] == 1 else "s", "peak": e["t"]}))
    fails = [e for e in ev if e["k"] == "lose" and e["v"] > 12]   # real losses are rare and the "close" bar (<=12 px) almost never hits; a loss is still the best tension clip
    if fails and not close:   # fail is the best format across IG + TikTok (12-15): cut up to 2 variants from different losses so the prime slot always has a fresh one
        for i, e in enumerate(sorted(random.sample(fails, min(2, len(fails))), key=lambda e: e["t"])):
            m.append(("fail" if i == 0 else "fail2", max(0, e["t"] - 4.5), e["t"] + 2.0, {"d": e.get("depth", 1), "peak": e["t"]}))
    top = max([e.get("score", 0) for e in ev] or [0])
    if dur > 60: t1c = min(dur - 1, 121); m.append(("climb", 1, t1c, {"score": f"{top:,}", "speed": round((t1c - 1) / 11, 2)}))   # premortem: 7-12 s clips (speed 6 gave 21 s)
    if mode == "daily": m.append(("daily", 1, 9, {}))
    boards = [e for e in ev if e["k"] == "board" and e.get("v", 0) >= 3]
    if boards: e = random.choice(boards); m.append(("quiz", e["t"] + 1.45, e["t"] + 7.5, {"freeze": 2.5}))
    return m

def make_clip(rec, name, t0, t1, info, audio, out, ending):
    tmp = tempfile.mkdtemp(); speed = info.get("speed", 1)
    hook = random.choice(HOOKS[name.rstrip("2")]).format(**{k: v for k, v in info.items() if k not in ("speed", "peak", "freeze")})
    text_png(os.path.join(tmp, "hook.png"), split(hook), 92, footer=FOOTER)
    text_png(os.path.join(tmp, "end.png"), split(ending), 80, (255, 210, 63))
    freeze = info.get("freeze", 0)
    cold = .8 if speed == 1 and "peak" in info else 0
    pk = info.get("peak", t1)   # flash-forward: show the payoff first (premortem: hook in 0.5 s)
    clip_d = (t1 - t0) / speed + cold + freeze
    # audio: real-time slice, or plain music for a timelapse
    body = audio[int(t0 * SR): int(t1 * SR)] if speed == 1 else audio[int(5 * SR): int(5 * SR) + int((t1 - t0) / speed * SR)]
    a = np.concatenate([audio[int((pk - cold) * SR): int(pk * SR)] if cold else np.zeros(0), np.zeros(int(freeze * SR)), body])
    aw = os.path.join(tmp, "a.wav")
    with wave.open(aw, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    e0 = max(0, clip_d - 2.2)
    fit = f"fps=30,scale={GW}:{GH}:flags=lanczos,pad={W}:{H}:{GX}:{TOP}:color=0x2c1d36,setsar=1"
    src_main, src_cold = ("[va]", "[vb]") if cold else ("[0:v]", "")
    main = ("[0:v]split=2[va][vb];" if cold else "") + f"{src_main}trim={t0}:{t1},setpts=(PTS-STARTPTS)/{speed},{fit}" + (f",tpad=start_duration={freeze}:start_mode=clone" if freeze else "")
    pre = f"{src_cold}trim={pk - cold}:{pk},setpts=PTS-STARTPTS,{fit}[c];" if cold else ""
    flt = (main.split(";")[0] + ";" if cold else "") + (pre if cold else "") + (main.split(";", 1)[1] if cold else main)
    flt = (flt + ("[m];[c][m]concat=n=2:v=1:a=0[g];" if cold else "[g];") +
           f"[g][1:v]overlay=0:0:enable='lt(t,{e0})'[h];[h][2:v]overlay=0:0:enable='gte(t,{e0})',format=yuv420p[v]")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(rec, "session.webm"), "-i", os.path.join(tmp, "hook.png"), "-i", os.path.join(tmp, "end.png"), "-i", aw,
         "-filter_complex", flt, "-map", "[v]", "-map", "3:a", "-t", f"{clip_d:.2f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    import lanternfold; lanternfold.safe_brand(out)
    return hook

def main():
    rec, outd = sys.argv[1], sys.argv[2]; os.makedirs(outd, exist_ok=True)
    meta = json.load(open(os.path.join(rec, "events.json"))); ev = meta["ev"]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(rec, "session.webm")]).decode())
    audio = soundtrack(ev, dur); res = []
    for name, t0, t1, info in pick_moments(ev, dur, meta["mode"]):
        t1 = min(t1, dur - .2)
        if t1 - t0 < 2: continue
        out = os.path.join(outd, f"pp_{name}.mp4")
        ending = {"quiz": "Answer in the comments!"}.get(name, "Play free: ranta46.github.io/paintparade")   # TikTok has no clickable link: show the address itself
        hook = make_clip(rec, name, t0, t1, info, audio, out, ending); res.append({"format": name, "file": out, "hook": hook})
        print(name, hook, out)
    json.dump(res, open(os.path.join(outd, "clips.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
