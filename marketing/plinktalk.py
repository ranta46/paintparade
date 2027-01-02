"""PLINK TALK format (2026-12-31): Plink-led character Short. Plink is BIG on screen and talks to "you";
the real game plays in a small window beside him (he points at it with his baton). No static end card: the clip ends on a
Plink line and loops back to his first line.
Why (data, GOALS.md DATA RULE 12-31 + TremenVR/analysis/DEEP_ANALYSIS_LOG.md): YouTube gameplay-recording Shorts got 0-4 views,
character Shorts where Plink talks to the viewer got 200-513; static end cards = dead screen that kills loops.
Refs: "2027 is coming buddy" (On4t Dec 27 2026: one flat line -> bass drop -> walk out), Lucas the Spider (cute character
talking to camera, 19-85 s shorts -> plush + TV series), our best 12 h IG skip = YEAR calm open 60.5%.
  python3 plinktalk.py <rec_dir> <out.mp4> <variant>      variant: nye | day1 | day1long | blob | blobshort | bloblong
2027-01-01: FRAME-0 RULE (GOALS.md DATA RULE 12-31 #2): first line starts at 0.0 s with its bubble already on screen, first mood
must be wide-eyed (shock/hype), a pop blip at 0.0 s. FUNNEL: on "name" beats the sub-line becomes a search pill
"search: plink paint parade" (people search, links are not clickable on TT/IG).
Voice = plink.say_wav (FIXED, ip/PLINK.md). Then loudnorm (RUNBOOK).
"""
import sys, os, json, math, random, subprocess, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import plink, cut
W, H, SR, FONT = cut.W, cut.H, cut.SR, cut.FONT
WX, WY, WW = 600, 250, 440; WH = int(WW * 1280 / 720) // 2 * 2       # game window (top right, out of the TikTok UI zone)
R = 285; PCX, PCY = 320, 1255                                          # Plink big, left; feet ~73% height
INK = (20, 10, 26)

# beats: (dur, line, mood, window) window = ("grey", story_idx) | ("play", story_idx, f0, f1) | ("colour", story_idx) ; extra flags in a dict
VARIANTS = {
    "nye": dict(hook="PLINK HAS A MESSAGE FOR YOU", beats=[
        (2.6, "Psst... you. Yes, you.", "flat", ("grey", 0), {}),
        (2.6, "2026 made my town grey.", "glance", ("grey", 0), {}),
        (2.2, "But I have a plan.", "smile", ("grey", 0), {}),
        (2.8, "You tap. I paint!", "hype", ("play", 0, 0, .45), {}),
        (3.0, "Pop it! Pop it!", "hype", ("play", 0, .45, 1), {}),
        (2.2, "Look! Colour is back!", "hype", ("colour", 0), {}),
        (3.0, "2027 is coming, buddy...", "flat", ("grey", 1), {"hush": 1}),
        (3.2, "...and YOU are coming with me!", "hype", ("play", 1, 0, 1), {"drop": 1}),
        (2.8, "One tap. Free. Paint with me!", "hype", ("colour", 1), {"name": 1}),
        (2.4, "See you in 2027?", "smile", ("colour", 1), {"name": 1}),
    ]),
    "day1": dict(hook="DAY 1 OF 2027 WITH PLINK", beats=[
        (2.4, "Psst... you. Day one!", "flat", ("grey", 1), {}),
        (2.2, "My town is still grey.", "glance", ("grey", 1), {}),
        (3.6, "Day one job: paint it with me!", "hype", ("play", 1, 0, 1), {}),
        (2.2, "YES! Colour!", "hype", ("colour", 1), {"drop": 1}),
        (2.4, "Happy 2027, buddy!", "hype", ("colour", 1), {"name": 1}),
        (2.6, "Comment yes if you're in!", "smile", ("colour", 1), {"name": 1}),
    ]),
    "day1long": dict(hook="DAY 1 OF 2027 WITH PLINK", beats=[
        (2.4, "Psst... you. Day one!", "flat", ("grey", 1), {}),
        (2.4, "My town is still grey.", "glance", ("grey", 1), {}),
        (2.4, "Day one job...", "smile", ("grey", 1), {}),
        (3.4, "...paint it with me!", "hype", ("play", 1, 0, 1), {}),
        (2.0, "YES! Colour!", "hype", ("colour", 1), {}),
        (2.4, "Wait. One more is grey.", "shock", ("grey", 2), {}),
        (3.4, "You tap. I paint!", "hype", ("play", 2, 0, 1), {}),
        (2.2, "Ice cream is back!", "hype", ("colour", 2), {"drop": 1}),
        (2.6, "Happy 2027, buddy!", "hype", ("colour", 2), {"name": 1}),
        (2.4, "One tap. Free. Play with me!", "hype", ("colour", 2), {"name": 1}),
        (2.6, "Comment yes if you're in!", "smile", ("colour", 2), {"name": 1}),
    ]),
    # 2027-01-01 NEW: BLOB - earnest setup -> deadpan absurd punchline (Volume gaming Dec 31: 4 accounts, 47x, up from 35x)
    # x round-character self-image lip-sync trend (Virlo Dec 29 Fresh "me no fat, me fluffy" pets, 236 creators, 12.2M top;
    # structure only, no audio/words) x binary comment ask (0 comments on 24 open asks -> make the answer one word).
    "blob": dict(hook="PLINK IS NOT A BLOB", drop_msg="PAINT IT!", beats=[
        (2.3, "I am NOT a blob!", "shock", ("grey", 0), {}),
        (2.6, "I am a drum major. Very serious.", "flat", ("grey", 0), {}),
        (3.0, "Watch. Serious painting.", "glance", ("play", 0, 0, .5), {}),
        (3.0, "Pop it! Pop it! Pop it!", "hype", ("play", 0, .5, 1), {}),
        (2.2, "...I wobbled.", "flat", ("colour", 0), {"hush": 1}),
        (2.4, "Okay. A LITTLE blob.", "smile", ("colour", 0), {}),
        (2.8, "A blob who paints YOUR town!", "hype", ("play", 1, 0, 1), {"drop": 1}),
        (2.8, "Search Plink Paint Parade!", "hype", ("colour", 1), {"name": 1}),
        (2.8, "Blob or drum major? Comment!", "smile", ("colour", 1), {"name": 1}),
    ]),
    "blobshort": dict(hook="PLINK IS NOT A BLOB", beats=[
        (2.3, "I am NOT a blob!", "shock", ("grey", 0), {}),
        (2.6, "I am a drum major. Very serious.", "flat", ("grey", 0), {}),
        (3.4, "Watch. Serious painting.", "glance", ("play", 0, 0, 1), {}),
        (2.2, "...I wobbled.", "flat", ("colour", 0), {"hush": 1}),
        (2.6, "Okay. A LITTLE blob.", "smile", ("colour", 0), {"name": 1}),
        (2.8, "Blob or drum major? Comment!", "smile", ("colour", 0), {"name": 1}),
    ]),
    "bloblong": dict(hook="PLINK IS NOT A BLOB", drop_msg="PAINT IT!", beats=[
        (2.3, "I am NOT a blob!", "shock", ("grey", 0), {}),
        (2.6, "I am a drum major. Very serious.", "flat", ("grey", 0), {}),
        (3.0, "Watch. Serious painting.", "glance", ("play", 0, 0, .5), {}),
        (3.0, "Pop it! Pop it! Pop it!", "hype", ("play", 0, .5, 1), {}),
        (2.2, "...I wobbled.", "flat", ("colour", 0), {"hush": 1}),
        (2.4, "That was a serious wobble.", "glance", ("grey", 1), {}),
        (3.2, "Drum majors paint fast!", "hype", ("play", 1, 0, 1), {}),
        (2.2, "...wobble wobble.", "flat", ("colour", 1), {}),
        (2.4, "Okay. A LITTLE blob.", "smile", ("colour", 1), {}),
        (2.8, "A blob who paints YOUR town!", "hype", ("play", 2, 0, 1), {"drop": 1}),
        (2.8, "Search Plink Paint Parade!", "hype", ("colour", 2), {"name": 1}),
        (2.8, "Blob or drum major? Comment!", "smile", ("colour", 2), {"name": 1}),
    ]),
    # 2027-01-02 NEW: EPISODE "Plink vs the Grey" - a numbered cliffhanger SERIES (TikTok Next 2027 report: short dramas =
    # #1 creator growth, signals "My Lore Gets Longer", searches "Part 3" / "When is the next drop?"; Screen Time 57 eps 430M)
    # x "Do you get deja vu?" (Virlo/TrendRundown Jan 1: 81 videos, 29.2M views, face fills the frame, one flat question;
    # structure only, no sound) x our lore (the grey look-alike that says "...Plink?" / "You forgot me."). 0 comments on 28
    # open/binary asks -> ask for the FOLLOW (part 2), not a comment. flags: ghost = grey look-alike alpha (0..1, "out" = runs
    # off right), grey = the look-alike speaks (grey bubble, no voice: two slow sad drum thumps instead).
    "ep1": dict(hook="PLINK VS THE GREY · PART 1", drop_msg="COLOUR!", beats=[
        (2.4, "Wait. Did you see that?!", "shock", ("play", 0, 0, .3), {}),
        (2.6, "Something grey. It looks like ME.", "glance", ("play", 0, .3, .6), {"ghost": .55}),
        (2.8, "Paint fast! Pop it! Pop it!", "hype", ("play", 0, .6, 1), {"ghost": .55}),
        (2.2, "Colour is back!", "hype", ("colour", 0), {"drop": 1}),
        (2.4, "...but it's still here.", "flat", ("grey", 1), {"ghost": 1, "hush": 1}),
        (2.6, "...Plink?", "shock", ("grey", 1), {"ghost": 1, "grey": 1}),
        (2.4, "It knows my NAME?!", "shock", ("play", 1, 0, .5), {"ghost": "out"}),
        (2.8, "Part 2 tomorrow. Follow me!", "smile", ("play", 1, .5, 1), {"name": 1}),
        (2.6, "Or see it in my game!", "hype", ("colour", 1), {"name": 1}),
    ]),
    "ep2": dict(hook="PLINK VS THE GREY · PART 2", beats=[
        (2.4, "Part 2! It came back!", "shock", ("play", 2, 0, .4), {"ghost": .8}),
        (2.6, "You forgot me.", "flat", ("play", 2, .4, .6), {"ghost": 1, "grey": 1}),
        (3.0, "Forgot WHO?! Paint, paint!", "hype", ("play", 2, .6, 1), {"ghost": "out"}),
        (2.2, "...it ran away again.", "flat", ("colour", 2), {"hush": 1}),
        (2.8, "Who IS it? Part 3 tomorrow!", "smile", ("colour", 2), {"name": 1}),
        (2.6, "Search Plink Paint Parade!", "hype", ("colour", 2), {"name": 1}),
    ]),
    "eplong": dict(hook="PLINK VS THE GREY · PART 1+2", drop_msg="COLOUR!", beats=[
        (2.4, "Wait. Did you see that?!", "shock", ("play", 0, 0, .3), {}),
        (2.6, "Something grey. It looks like ME.", "glance", ("play", 0, .3, .6), {"ghost": .55}),
        (2.8, "Paint fast! Pop it! Pop it!", "hype", ("play", 0, .6, 1), {"ghost": .55}),
        (2.2, "Colour is back!", "hype", ("colour", 0), {"drop": 1}),
        (2.4, "...but it's still here.", "flat", ("grey", 1), {"ghost": 1, "hush": 1}),
        (2.6, "...Plink?", "shock", ("grey", 1), {"ghost": 1, "grey": 1}),
        (2.4, "It knows my NAME?!", "shock", ("play", 1, 0, .5), {"ghost": "out"}),
        (2.6, "Next day. It came back!", "shock", ("play", 1, .5, 1), {"ghost": .8}),
        (2.6, "You forgot me.", "flat", ("grey", 2), {"ghost": 1, "grey": 1}),
        (3.0, "Forgot WHO?! Paint, paint!", "hype", ("play", 2, 0, 1), {"ghost": "out"}),
        (2.2, "...it ran away again.", "flat", ("colour", 2), {"hush": 1}),
        (2.8, "Who IS it? Follow for part 3!", "smile", ("colour", 2), {"name": 1}),
        (2.6, "Search Plink Paint Parade!", "hype", ("colour", 2), {"name": 1}),
    ]),
}

def wrap(d, txt, font, maxw):
    out, ln = [], ""
    for w_ in txt.split():
        if d.textlength((ln + " " + w_).strip(), font=font) > maxw and ln: out.append(ln); ln = w_
        else: ln = (ln + " " + w_).strip()
    return out + [ln]

def main():
    rec, out, var = sys.argv[1], sys.argv[2], sys.argv[3]
    V = VARIANTS[var]; beats = V["beats"]
    ev = json.load(open(os.path.join(rec, "events.json")))["ev"]
    samples = np.array([[e["t"], e["v"]] for e in ev if e["k"] == "left"])
    st_ev = [(e["t"], e["v"]) for e in ev if e["k"] == "story"]
    seg = {}
    for s in plink.segs_all(ev):
        si = max([v for t_, v in st_ev if t_ <= s["a"]] or [0])
        if s["end"] == "clear" and si not in seg: seg[si] = s
    # ---- timeline
    parts, t = [], 0.0          # (out_t, dur, src_a, src_b) ; src_b == src_a + tiny for holds
    for dur, line, mood, win, fl in beats:
        s = seg[win[1]]
        if win[0] == "grey": a = s["a"] - .6; parts.append((t, dur, a, a))
        elif win[0] == "colour": a = s["b"] + .5; parts.append((t, dur, a, a))
        else: a = s["a"] + (s["b"] - s["a"]) * win[2]; b = s["a"] + (s["b"] - s["a"]) * win[3]; parts.append((t, dur, a, b))
        t += dur
    dur = t
    def src_t(tt):
        for o, d_, a, b in parts:
            if tt < o + d_ + 1e-6: return a + (tt - o) / d_ * (b - a)
        return parts[-1][3]
    def frac_at(tt):
        k = next(i for i, p in enumerate(parts) if tt < p[0] + p[1] + 1e-6 or i == len(parts) - 1)
        si = beats[k][3][1]; s = seg[si]; tot = max(1, plink.left_at(samples, s["a"] + .3))
        if beats[k][3][0] == "colour": return 1.0
        return max(0, min(1, 1 - plink.left_at(samples, src_t(tt)) / tot))
    # ---- voice
    cache = os.path.join(HERE, ".voice_cache"); lines = []
    t = 0.0
    for dur_, line, mood, win, fl in beats:
        x = np.zeros(int(.2 * SR)) if fl.get("grey") else plink.say_wav(line, cache); lines.append((t + (0 if not lines else .12), line, mood, x, len(x) / SR, fl)); t += dur_
    # ---- audio: soundtrack from the played pops, hush before the drop, bass drop
    mev = []
    for o, d_, a, b in parts:
        if b - a > .01:
            for e in ev:
                if a <= e["t"] < b and e["k"] in ("p", "clear"): mev.append({**e, "t": o + (e["t"] - a) / (b - a) * d_})
    music = cut.soundtrack(mev, dur)[: int(dur * SR)] * .5
    # 2027-01-01 deep analysis: NO DEAD AIR. Talk Shorts had digital silence (-120 dB) at 1.5-2.4 s between lines while the
    # grey window sat still (IG skip 80-91 %); our best-skip reel (plink_story_b, 64.9 %) never drops below -20 dB in 0-5 s.
    # A soft sustained chord bed (same chords/tempo as cut.soundtrack) keeps sound under every gap (hush beats still fade it).
    bed = np.zeros_like(music); tt_ = np.arange(len(bed)) / SR
    chords = [[261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7]]
    seg_n = int(8 * .42 * SR)
    for k in range(0, len(bed), seg_n):
        c = chords[(k // seg_n) % 4]; sl = slice(k, min(len(bed), k + seg_n)); x = tt_[sl]
        bed[sl] = sum(np.sin(2 * np.pi * f * x) for f in c) / 3 * (1 + .25 * np.sin(2 * np.pi * 2.38 * x))
        e_ = np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / (.03 * SR)); bed[sl] *= e_
    bed *= np.minimum(1, tt_ / .05) * .07
    music = music + bed
    t = 0.0
    for dur_, line, mood, win, fl in beats:
        i0, i1 = int(t * SR), int((t + dur_) * SR)
        if fl.get("hush"): music[i0:i1] *= np.linspace(1, .08, i1 - i0)
        if fl.get("drop"):
            n = int(.9 * SR); tt = np.arange(n) / SR; f = 70 * np.exp(-tt * 1.2)
            boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3.5) * .9 + np.random.default_rng(1).standard_normal(n) * .12 * np.exp(-tt * 9)
            music[i0:i0 + n] += boom[: len(music) - i0]
        if fl.get("grey"):                                  # the Grey's "voice": two slow, sad drum thumps (lore: a sad slow drum)
            for k_, off in enumerate((.05, .95)):
                n = int(.7 * SR); tt = np.arange(n) / SR; f = (92 if k_ == 0 else 78) * np.exp(-tt * .8)
                th = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 5) * .8
                j = i0 + int(off * SR); music[j:j + n] += th[: max(0, len(music) - j)]
        t += dur_
    nb = int(.07 * SR); tb = np.arange(nb) / SR                        # frame-0 rule: a pop blip inside 0.2 s
    music[:nb] += np.sin(2 * np.pi * (900 - 3000 * tb) * tb) * np.exp(-tb * 40) * .8
    voice = np.zeros_like(music); duck = np.ones_like(music)
    for t0, line, mood, x, ln, fl in lines:
        i = int(t0 * SR); n = min(len(x), len(voice) - i)
        voice[i:i + n] += x[:n]; duck[max(0, i - 2400):i + n + 4800] = .45
    duck = np.convolve(duck, np.ones(2400) / 2400, mode="same")
    mix = music * duck + voice; mix = mix / max(1e-6, np.abs(mix).max()) * .89
    tmp = tempfile.mkdtemp(); aw = os.path.join(tmp, "a.wav")
    with wave.open(aw, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    # ---- RGBA layer: background with a hole for the game window, Plink, bubble, text
    SPR = {m: plink.sprite(R, m) for m in ("hype", "shock", "smile", "flat", "glance")}
    from PIL import ImageOps
    g_ = plink.sprite(150, "flat"); gray = ImageOps.grayscale(g_.convert("RGB")).point(lambda v: int(60 + v * .45))
    GHOST = Image.merge("RGBA", (gray, gray, gray, g_.split()[3]))
    bstart = [sum(b[0] for b in beats[:k]) for k in range(len(beats))]
    def ghost_state(tt):                                  # (alpha, x shift) of the grey look-alike
        k = max(i for i in range(len(beats)) if bstart[i] <= tt + 1e-9); gv = beats[k][4].get("ghost", 0)
        pv = beats[k - 1][4].get("ghost", 0) if k else 0; pv = 1 if pv == "out" else pv; p_ = min(1, (tt - bstart[k]) / .4)
        if gv == "out": return max(0, 1 - (tt - bstart[k]) / 1.2), (tt - bstart[k]) * 420
        if pv == "out": pv = 0
        return pv + (gv - pv) * p_, 0
    f_hook = ImageFont.truetype(FONT, 66); f_bub = ImageFont.truetype(FONT, 70); f_nm = ImageFont.truetype(FONT, 44); f_sm = ImageFont.truetype(FONT, 34)
    f_big = ImageFont.truetype(FONT, 150); f_tag = ImageFont.truetype(FONT, 38)
    dd = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    hook = V["hook"]
    while dd.textlength(hook, font=f_hook) > W * .92: f_hook = ImageFont.truetype(FONT, f_hook.size - 4)
    lay = os.path.join(tmp, "layer.mov")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "qtrle", lay], stdin=subprocess.PIPE)
    rnd = random.Random(7); dots = [(rnd.randint(0, W), rnd.randint(0, H), rnd.randint(6, 16), rnd.random() * 6.28) for _ in range(60)]
    pal = [(255, 90, 100), (255, 160, 40), (255, 210, 63), (90, 210, 110), (70, 140, 255), (255, 120, 200)]
    drop_t = [sum(b[0] for b in beats[:k]) for k, b in enumerate(beats) if b[4].get("drop")]
    for fi in range(int(dur * 30)):
        t = fi / 30; fr = frac_at(t)
        k = next(i for i, p in enumerate(parts) if t < p[0] + p[1] or i == len(parts) - 1)
        g = int(70 + 0 * fr); base = tuple(int(70 * (1 - fr) + c * fr) for c in (60, 34, 84))    # bg: grey -> Plink purple as colour returns
        im = Image.new("RGBA", (W, H), base + (255,)); d = ImageDraw.Draw(im)
        for x_, y_, r_, ph in dots:                       # paint dots: grey when the picture is grey, colour when it comes back
            c_ = pal[(x_ + y_) % 6]; c_ = tuple(int(120 * (1 - fr) + cc * fr) for cc in c_)
            yy = (y_ - t * 25) % H; d.ellipse((x_ - r_, yy - r_, x_ + r_, yy + r_), fill=c_ + (90,))
        # window frame + hole
        d.rounded_rectangle((WX - 12, WY - 12, WX + WW + 12, WY + WH + 12), 30, fill=(255, 210, 63, 255), outline=INK + (255,), width=6)
        d.rectangle((WX, WY, WX + WW, WY + WH), fill=(0, 0, 0, 0))
        # hook
        d.text(((W - d.textlength(hook, font=f_hook)) / 2, 70), hook, font=f_hook, fill=(255, 255, 255), stroke_width=6, stroke_fill=INK)
        # fireworks + HELLO 2027 on the drop
        for dt in drop_t:
            if dt <= t < dt + 2.4:
                for bk in range(4):
                    t0 = dt + bk * .35
                    if not (t0 <= t < t0 + 1.3): continue
                    rr = random.Random(bk * 5 + 1); cx_, cy_ = rr.randint(WX + 60, WX + WW - 60), rr.randint(WY + 80, WY + 500)
                    p_ = (t - t0) / 1.3; rad = 40 + 220 * (1 - (1 - p_) ** 2); al = int(255 * (1 - p_))
                    for j in range(16):
                        an = j / 16 * 6.283; d.ellipse((cx_ + math.cos(an) * rad - 10, cy_ + math.sin(an) * rad + 30 * p_ * p_ - 10, cx_ + math.cos(an) * rad + 10, cy_ + math.sin(an) * rad + 30 * p_ * p_ + 10), fill=pal[bk] + (al,))
        # the grey look-alike (bottom right, under the game name)
        ga, gx = ghost_state(t)
        if ga > .02:
            gh = GHOST.copy(); gh.putalpha(gh.split()[3].point(lambda v: int(v * ga)))
            wob = math.sin(t * 2.2) * 6
            im.alpha_composite(gh, (int(770 - GHOST.size[0] / 2 + gx), int(1330 + wob)))
        # Plink
        cur = next((l for l in reversed(lines) if l[0] <= t), lines[0]); talk = cur[0] <= t < cur[0] + cur[4]
        sp = SPR[cur[2]]; sq = 1 + (.06 * math.sin(t * 26) if talk else .02 * math.sin(t * 4))
        hop = abs(math.sin(t * (8 if talk else 3))) * (26 if talk else 8)
        if t - cur[0] < .25: hop += (1 - (t - cur[0]) / .25) * 50
        spr = sp.resize((sp.size[0], int(sp.size[1] * sq)), Image.LANCZOS)
        S_ = sp.size[0]; im.alpha_composite(spr, (int(PCX - S_ * .42), int(PCY - spr.size[1] * .58 - hop)))
        d.text((PCX - d.textlength("PLINK", font=f_tag) / 2 - 20, PCY + int(R * 1.18)), "PLINK", font=f_tag, fill=(255, 210, 63), stroke_width=5, stroke_fill=INK)
        # game name under the window (always on, no end card)
        nm = beats[k][4].get("name")
        sub = "search: plink paint parade" if nm else "free · 1 tap · no download"
        if nm:                                            # FUNNEL 01-01: white search pill on name beats
            d.rounded_rectangle((WX - 20, WY + WH + 80, W - 10, WY + WH + 140), 30, fill=(255, 255, 255, 255), outline=INK + (255,), width=5)
        for txt_, fnt, y_, col in (("Plink! Paint Parade", f_nm, WY + WH + 26, (255, 210, 63)), (sub, f_sm, WY + WH + 90, (40, 20, 50) if nm else (255, 255, 255))):
            fnt_ = ImageFont.truetype(FONT, int(fnt.size * (1.2 if nm and txt_.startswith("Plink") else 1)))
            while d.textlength(txt_, font=fnt_) > W - WX + 20: fnt_ = ImageFont.truetype(FONT, fnt_.size - 2)
            x_ = min(W - 14 - d.textlength(txt_, font=fnt_), WX + WW / 2 - d.textlength(txt_, font=fnt_) / 2)
            d.text((x_, y_), txt_, font=fnt_, fill=col, stroke_width=0 if col == (40, 20, 50) else 4, stroke_fill=INK)
        # bubble (left column above Plink)
        if t >= cur[0]:
            pop = 1 if cur is lines[0] and t < .5 else min(1, (t - cur[0]) / .12)   # frame 0: bubble already on
            if pop > .3 and cur[5].get("grey"):           # the Grey speaks: grey bubble above it, right side
                fb = f_bub; ls = wrap(d, cur[1], fb, 400); lh = fb.size + 12
                bw = max(d.textlength(l_, font=fb) for l_ in ls) + 70; bh = lh * len(ls) + 44
                bx, by = min(590, W - bw - 20), 1196
                d.rounded_rectangle((bx, by, bx + bw, by + bh), 36, fill=(150, 150, 158, 245), outline=INK + (255,), width=7)
                d.polygon([(bx + 120, by + bh - 4), (bx + 200, by + bh - 4), (bx + 170, by + bh + 50)], fill=(150, 150, 158, 245))
                for j, l_ in enumerate(ls): d.text((bx + 35, by + 18 + j * lh), l_, font=fb, fill=(40, 40, 48))
            elif pop > .3:
                fb = f_bub; ls = wrap(d, cur[1], fb, 470)
                while len(ls) > 3: fb = ImageFont.truetype(FONT, fb.size - 6); ls = wrap(d, cur[1], fb, 470)
                lh = fb.size + 12; bw = max(d.textlength(l_, font=fb) for l_ in ls) + 70; bh = lh * len(ls) + 44
                bx, by = 36, 760 - bh
                d.rounded_rectangle((bx, by, bx + bw, by + bh), 36, fill=(255, 255, 255, 248), outline=INK + (255,), width=7)
                d.polygon([(bx + 150, by + bh - 4), (bx + 240, by + bh - 4), (bx + 230, by + bh + 80)], fill=(255, 255, 255, 248))
                d.line([(bx + 150, by + bh), (bx + 230, by + bh + 80), (bx + 240, by + bh)], fill=INK + (255,), width=7)
                for j, l_ in enumerate(ls): d.text((bx + 35, by + 18 + j * lh), l_, font=fb, fill=(255, 60, 90) if cur[2] == "shock" else (40, 20, 50))
        for dt in drop_t:
            if dt <= t < dt + 2.4:
                msg = V.get("drop_msg", "HELLO 2027!"); a_ = int(255 * min(1, (t - dt) / .12, (dt + 2.4 - t) / .3)); fb_ = f_big
                mw = W * .9 if msg.startswith("HELLO") else WW + 60           # 01-01: non-2027 drop text sits on the game window, never over the bubble
                while d.textlength(msg, font=fb_) > mw: fb_ = ImageFont.truetype(FONT, fb_.size - 6)
                mx = (W - d.textlength(msg, font=fb_)) / 2 if msg.startswith("HELLO") else WX + WW / 2 - d.textlength(msg, font=fb_) / 2
                d.text((mx, WY + 360), msg, font=fb_, fill=(255, 210, 63, a_), stroke_width=12, stroke_fill=INK + (a_,))
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait()
    # ---- window video from the real recording
    fit = f"fps=30,scale={WW}:{WH}:flags=lanczos,setsar=1"; flt = f"[0:v]split={len(parts)}" + "".join(f"[s{i}]" for i in range(len(parts))) + ";"
    for i, (o, d_, a, b) in enumerate(parts):
        if b - a < .01: flt += f"[s{i}]trim=start={a:.3f}:duration=0.1,setpts=PTS-STARTPTS,{fit},tpad=stop_mode=clone:stop_duration={d_:.3f},trim=duration={d_:.3f}[p{i}];"
        else: flt += f"[s{i}]trim={a:.3f}:{b:.3f},setpts=(PTS-STARTPTS)*{d_ / (b - a):.4f},{fit},trim=duration={d_:.3f}[p{i}];"
    flt += "".join(f"[p{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=1:a=0[g];color=c=black:s={W}x{H}:r=30:d={dur:.2f}[bg];[bg][g]overlay={WX}:{WY}[b1];[b1][1:v]overlay=0:0,format=yuv420p[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(rec, "session.webm"), "-i", lay, "-i", aw, "-filter_complex", flt,
                    "-map", "[v]", "-map", "2:a", "-t", f"{dur:.2f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print(json.dumps({"out": out, "dur": round(dur, 2), "lines": [(round(l[0], 2), l[1], round(l[4], 2)) for l in lines]}))

if __name__ == "__main__":
    main()
