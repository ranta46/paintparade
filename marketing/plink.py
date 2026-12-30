"""PLINK COMMENTARY format (2026-12-20): every clip is Plink, the game's character, reacting live to real gameplay.
Owner idea (ip/PLINK.md): character game commentary + the same character inside the game = an IP and a reason to play THIS game.
Structure (references.md 12-20): open on Plink's LOUDEST reaction (payoff/loss first, voice + bubble from frame 1), then the run with
a live "N pixels left" counter (reveal format), Plink narrating the tense moments (new row, last pixels, mistakes > clean solves),
end on the payoff so it loops. Voice is fixed forever in ip/PLINK.md "Voice" (piper en-us-amy-low + pitch).
  python3 plink.py <rec_dir> <out.mp4> <reveal|fail> <target_secs> "<hook>" <first_board> <n_boards> [seed]
  reveal: boards first_board..first_board+n-1 must all be cleared. fail: boards from first_board up to the lost board.
"""
import sys, os, json, random, subprocess, tempfile, wave, math, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cairocffi as cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cut
W, H, TOP, GW, GH, GX, SR, FONT = cut.W, cut.H, cut.TOP, cut.GW, cut.GH, cut.GX, cut.SR, cut.FONT
BG = (44, 29, 54)
# ---- Plink's voice: FIXED (ip/PLINK.md). Never change these values.
VOICE_MODEL = os.environ.get("PLINK_VOICE", "/home/claude/voices/voice-en-us-amy-low/en-us-amy-low.onnx")
VOICE_LEN, VOICE_PITCH, VOICE_TEMPO = 0.85, 1.26, 1.05     # piper --length-scale 0.85; +4 semitones (x1.26); 5% faster
VOICE_SRC_SR = 16000
OV_Y = 1330; OV_H = H - OV_Y          # Plink overlay band (bottom of the frame)

def say_wav(text, cache):
    os.makedirs(cache, exist_ok=True)
    f = os.path.join(cache, hashlib.md5(text.encode()).hexdigest() + ".wav")
    if not os.path.exists(f):
        raw = f + ".raw.wav"
        subprocess.run([sys.executable, "-m", "piper", "-m", VOICE_MODEL, "-f", raw, "--length-scale", str(VOICE_LEN)], input=text.encode(), check=True, capture_output=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af",
                        f"asetrate={VOICE_SRC_SR}*{VOICE_PITCH},aresample={SR},atempo={VOICE_TEMPO / VOICE_PITCH:.4f},highpass=f=120,acompressor=threshold=-18dB:ratio=3",
                        "-ac", "1", "-ar", str(SR), f], check=True)
    with wave.open(f) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x / max(1e-6, np.abs(x).max()) * .95

# ---- Plink sprite (same drawing as ip/plink_draw.py, plus a "shock" mood)
def sprite(R, mood):
    S = int(R * 3.6); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(s)
    cx, cy = S * .42, S * .58; INK = (.227, .137, .251)
    def rr(x, y, w, h, r):
        c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.save(); c.translate(cx, cy + R * 1.02); c.scale(1, .18); c.set_source_rgba(0, 0, 0, .25); c.arc(0, 0, R * .95, 0, 7); c.fill(); c.restore()
    c.new_path(); c.move_to(cx - R, cy)
    c.curve_to(cx - R, cy - R * 1.15, cx + R, cy - R * 1.15, cx + R, cy)
    c.curve_to(cx + R, cy + R * .6, cx + R * .75, cy + R * .95, cx + R * .5, cy + R * .95)
    c.curve_to(cx + R * .42, cy + R * 1.25, cx + R * .22, cy + R * 1.25, cx + R * .18, cy + R * .95)
    c.curve_to(cx, cy + R * 1.0, cx - R * .2, cy + R * .98, cx - R * .35, cy + R * .95)
    c.curve_to(cx - R * .42, cy + R * 1.12, cx - R * .62, cy + R * 1.12, cx - R * .66, cy + R * .9)
    c.curve_to(cx - R * .9, cy + R * .75, cx - R, cy + R * .45, cx - R, cy); c.close_path()
    gr = cairo.LinearGradient(cx - R, cy - R, cx + R, cy + R)
    for i, col in enumerate([(1, .48, .78), (1, .30, .37), (1, .62, .11), (1, .82, .25), (.24, .81, .43), (.23, .53, 1)]): gr.add_color_stop_rgb(i / 5, *col)
    c.set_source(gr); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(R * .06); c.stroke()
    c.set_source_rgba(1, 1, 1, .45); c.save(); c.translate(cx - R * .45, cy - R * .55); c.rotate(-.5); c.scale(1, .55); c.arc(0, 0, R * .22, 0, 7); c.fill(); c.restore()
    big = 1.25 if mood == "shock" else 1
    gx = {"glance": .1}.get(mood, .04)            # 12-22 stare format: sideways glance = the one small reaction
    for dx in (-.33, .33):
        c.set_source_rgb(1, 1, 1); c.save(); c.translate(cx + dx * R, cy - R * .18); c.scale(1, 1.15); c.arc(0, 0, R * .2 * big, 0, 7); c.restore(); c.fill()
        c.set_source_rgb(*INK); c.arc(cx + dx * R + R * gx, cy - R * .15, R * (.07 if mood == "shock" else .1), 0, 7); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(cx + dx * R + R * (gx + .04), cy - R * .2, R * .035, 0, 7); c.fill()
        if mood in ("flat", "glance"):            # heavy deadpan eyelid
            c.save(); c.translate(cx + dx * R, cy - R * .18); c.scale(1, 1.15); c.rectangle(-R * .25, -R * .25, R * .5, R * .2); c.clip()
            c.arc(0, 0, R * .21, 0, 7); c.set_source(gr); c.fill(); c.restore()
            c.set_source_rgb(*INK); c.set_line_width(R * .045); c.move_to(cx + dx * R - R * .2, cy - R * .23); c.line_to(cx + dx * R + R * .2, cy - R * .23); c.stroke()
    c.set_source_rgb(*INK)
    if mood in ("flat", "glance"):
        c.set_line_width(R * .05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(cx - R * .14, cy + R * .2); c.line_to(cx + R * .14, cy + R * .2); c.stroke()
    elif mood == "hype":
        c.move_to(cx - R * .22, cy + R * .12); c.curve_to(cx - R * .18, cy + R * .5, cx + R * .18, cy + R * .5, cx + R * .22, cy + R * .12); c.close_path(); c.fill()
        c.set_source_rgb(1, .45, .5); c.arc(cx, cy + R * .36, R * .09, 0, math.pi); c.fill()
    elif mood == "shock":
        c.save(); c.translate(cx, cy + R * .3); c.scale(1, 1.3); c.arc(0, 0, R * .13, 0, 7); c.restore(); c.fill()
    else:
        c.set_line_width(R * .05); c.arc(cx, cy + R * .12, R * .16, .3, math.pi - .3); c.stroke()
    c.set_source_rgba(1, .4, .5, .45)
    for dx in (-.58, .58): c.save(); c.translate(cx + dx * R, cy + R * .1); c.scale(1, .6); c.arc(0, 0, R * .11, 0, 7); c.restore(); c.fill()
    hx, hy = cx + R * .12, cy - R * .78
    c.save(); c.translate(hx, hy); c.rotate(.18)
    c.set_source_rgb(.29, .27, .38); rr(-R * .32, -R * .55, R * .64, R * .6, R * .08); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(R * .04); c.stroke()
    c.set_source_rgb(1, .82, .25); c.rectangle(-R * .32, -R * .05, R * .64, R * .1); c.fill(); c.arc(0, -R * .28, R * .08, 0, 7); c.fill()
    for i, col in enumerate([(1, .3, .37), (1, .62, .11), (1, .82, .25), (.24, .81, .43), (.23, .53, 1)]):
        c.set_source_rgb(*col); q = R * .12; c.rectangle(-q / 2 + (i - 2) * q * .35, -R * .55 - q * (i % 2 + 1) - q * .2 * i, q, q); c.fill()
    c.restore()
    up = mood in ("hype", "shock")
    c.set_source_rgb(*INK); c.set_line_width(R * .07); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(cx + R * .92, cy + R * .1); c.line_to(cx + R * 1.25, cy - R * (.55 if up else .35)); c.stroke()
    c.set_source_rgb(.55, .36, .2); c.set_line_width(R * .08); c.move_to(cx + R * 1.25, cy - R * (.55 if up else .35)); c.line_to(cx + R * 1.4, cy - R * (1.2 if up else .95)); c.stroke()
    c.set_source_rgb(1, .3, .37); c.arc(cx + R * 1.43, cy - R * (1.27 if up else 1.02), R * .1, 0, 7); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(R * .07)
    if mood == "shock": c.move_to(cx - R * .92, cy + R * .1); c.line_to(cx - R * 1.25, cy - R * .5)
    else: c.move_to(cx - R * .92, cy + R * .15); c.line_to(cx - R * 1.2, cy + R * .45)
    c.stroke()
    im = Image.frombuffer("RGBA", (S, S), bytes(s.get_data()), "raw", "BGRA", 0, 1)
    return im

def segs_all(ev):
    out, cur = [], None
    for e in ev:
        if e["k"] == "board": cur = (e["t"], e["v"])
        elif e["k"] in ("clear", "lose") and cur and (e["k"] == "lose" or e["v"] == cur[1]):
            out.append({"a": cur[0] + 1.2, "b": e["t"], "d": cur[1], "end": e["k"], "left": e["v"] if e["k"] == "lose" else 0}); cur = None
    return out

def left_at(samples, t):
    i = np.searchsorted(samples[:, 0], t); i = min(max(i, 0), len(samples) - 1); return int(samples[i, 1])

LINES = {"open_reveal": ["YES! POP IT!", "ZERO! YES!", "WOOO! Pop it!"],
         "open_fail": ["NO NO NO!", "Nooo! My parade!", "Wait, NO!"],
         "board": ["Board {d}! Let's parade!", "Board {d}. Easy!", "Here we go, board {d}!"],
         "next": ["Next parade!", "Again! Go go go!"],
         "creep": ["New row! Hurry!", "Ahh! The rows!", "Faster, faster!"],
         "combo": ["Pop pop pop!", "On fire!", "Unstoppable!"],
         "last": ["Last one... come on!", "So close!", "Pop it!!"],
         "clear": ["YES! Parade time!", "So clean!", "YES! Pop it!"],
         "lose": ["Nooo! One more parade!"],
         "slots": ["Slots full! No no no!", "Oh no, oh no!"],
         # 12-21 SMUG format (Volume Dec 2026 "earnest setup, then deadpan absurd punchline", 35x usual reach): calm boast at 0 s, no scream
         "open_smug-fail": ["Relax. I never lose.", "This board is easy.", "Watch a pro."],
         "open_smug-reveal": ["Easy. Watch me.", "I can do this blindfolded."],
         "end_smug-fail": ["...one more parade."], "end_smug-reveal": ["Told you."],
         # 12-22 STARE format (ppl.studio Dec 2026 "silent face caption", 74.5M top post): Plink silent + deadpan, caption across the middle,
         # one small reaction (sideways glance) at the last pixels, ONE quiet line at the payoff
         "last_stare": ["...come on.", "...hm."], "open_stare-fail": [""], "open_stare-reveal": [""], "end_stare-fail": ["...one more parade."], "end_stare-reveal": ["...pop it."],
         # 12-23 FLASH format (Volume Dec 21 2026 "flash the payoff, then here's how we got here", 9 accounts ~15x): 1.5 s of the payoff with a quiet
         # deadpan line, "10 SECONDS EARLIER" card, then calm boast and the run (no scream at 0 s: scream opens dropped until 01-05)
         "open_flash-fail": ["...how did this happen?"], "open_flash-reveal": ["...so clean."],
         "boast_flash-fail": ["Relax. I never lose.", "This board is easy."], "boast_flash-reveal": ["Easy. Watch me.", "Watch a pro."],
         # 12-23 FUNNEL end card (RUNBOOK FUNNEL FIRST: people search instead of typing URLs; Volume "hold the game name to the end" ~22x)
         "endcard": ["Search Paint Parade!"],
         # 12-24 STORY format (Volume Dec 22 2026 "silent looping visual, explanation in caption" 43.7x + POV hook 398x; presskit before/after hard cut;
         # Genshin "character demo"): Hue Town's grey pictures turn back to colour board by board, Plink reacts as the story character, each
         # resident's "joins the parade!" card is held = a demo of the parade members. Canon lines from the game (CH1/MEM in index.html).
         "open_story": ["Hue Town went grey?!"], "open_story-reveal": [""], "mid_story": ["Pop the grey!", "Colour, come back!"],
         "clear_story": ["Colour is back!", "YES! So clean!"], "end_story": ["Who IS the Grey?"]}
# Chapter 1 (index.html CH1 + MEM): board name, resident, Plink's board line
STORY = [("BAKERY", "Bun", "Bun's bakery is grey!"), ("FLOWER SHOP", "Petal", "Petal's flowers lost their red!"), ("ICE CREAM CART", "Scoop", "No colour, no ice cream!"),
         ("FISH POND", "Finn", "The pond is grey. Finn is sad!"), ("PAINTER HOUSE", "Dot", "Even the roof is grey!"), ("CLOCK TOWER", "Tock", "The Grey went up there!")]
# 12-25 Snow Day event (index.html EVC, record seed 54..56) + Chapter 2 Market Street (seed 6..11)
STORYX = {54: ("SNOWMAN", "Dice", "Dice made a snowman!"), 55: ("ICE RINK", "Revvy", "The ice is grey!"), 56: ("WINTER TREE", "Penny", "The tree lost its lights!"),
          6: ("FRUIT STAND", "Nickel", "The fruit is grey!"), 7: ("PEPPER STALL", "Chili", "No red peppers!"), 8: ("KITE SHOP", "Gusty", "Grey kites?!"),
          12: ("LUCKY GARDEN", "Clover", "Clover's garden is grey!"), 13: ("SKATE POND", "Skate", "The ice is grey!"), 14: ("ECHO TUNNEL", "Coco", "Hello? Hello? Grey!"), 15: ("PRISM FOUNTAIN", "Prism", "The fountain is grey!"), 16: ("PARK SWINGS", "Linky", "The swings are grey!"),
          18: ("LIGHTHOUSE", "Zoom", "The lighthouse is grey!"), 19: ("BOAT DOCK", "Bibi", "The boats are grey!"), 20: ("CANDY STAND", "Grabby", "Grey candy?! No!"),
          21: ("FISH TANK", "Crystal", "The fish are grey!"), 22: ("FIREWORKS BOAT", "Boomer", "My fireworks are grey!"), 23: ("DRUM STAGE", "Patch", "The drum stage is grey!"),
          9: ("TOY SHOP", "Mags", "The toys are grey!"), 10: ("GOLD SHOP", "Goldie", "Where is the gold?!"), 11: ("RAINBOW BRIDGE", "Shelly", "The bridge is grey!")}
def story_row(d): return STORY[d] if d < len(STORY) else STORYX.get(d, ("PICTURE", "A friend", "It's all grey!"))
# 12-25 GUESS format (Real Sound Feb 2026: "AEON Mall Akinator" VTuber 3.21M - viewers guess along, premise clear in seconds, comment bait;
# Virlo Dec 2026 rising "0 to 100 percent loading transformation"): the board name is hidden, counter = "WHAT IS IT? N% colour", name revealed on clear.
GUESS = os.environ.get("GUESS", "") == "1"
ENDCARD = float(os.environ.get("ENDCARD", "2.6"))
# 12-26 RANK format (Volume gaming Dec 24 2026 "reverse countdown with one-line verdicts", 5 accounts ~35x, 3rd week in the list; Marcel's lab
# Dec 22 2026: winning mascots have a readable personality + "room to play"; Whizzy: personality readable in one image): Plink ranks his parade
# members #N -> #1, each member's grey picture is repainted fast, Plink gives ONE loud verdict line, ends "Who is YOUR number one?" (comment bait).
RANK = os.environ.get("RANK", "") == "1"
# 12-27 HOST format + PLINK CANON CHANGE week 2 (ip/PLINK.md): Plink talks TO the viewer ("you") as his helper, loud by default. Why: GUESS long
# ("Guess! Comment it!") = TT 157, best TikTok since loud Plink; third-person/calm Plink fell to 28-55 on TT; 0 comments on 14 clips; Volume Dec 26
# 2026 "countdown / climax first" + yotrends Dec 26 top trend = kids' character cartoons. Viewer = Plink's helper: "Hey! You! Yes, YOU!" ->
# "Help me!" -> "You're doing it!" -> "YOU did it!" -> "<member> joins!" -> Plink points: "Your turn!" -> end card (funnel: you can play this).
HOST = os.environ.get("HOST", "") == "1"
# 12-28 NEWYEAR format (KOCCA 2026 white paper via Asiae Dec 16 2026: 69% buy a character for its look, 37.7% because it "represents my daily
# life or emotions"; memes fade in 1-2 weeks -> ride the moment; Volume Dec 26 "countdown that saves the best for last" ~29x): a timely,
# relatable countdown. Calm open (IG: calm opens skip 66-75% vs shock/scream 81-88%, HOST shock open 82.7%), loud payoff (TikTok likes loud):
# Plink's New Year fireworks went grey -> viewer helps repaint -> last pixels = "Three... two... one..." -> fireworks burst "HAPPY NEW YEAR!".
NY = os.environ.get("NY", "") == "1"
# 12-29 WISH format (Virlo Dec 28 2026 Fresh trend "What's your wish for 2027?" 214 creators, new this week, top 1.6M; Volume gaming Dec 28
# "reverse countdown with one-line verdicts" 41x (up from 35x; our RANK long = best TikTok since 12-25, 150); our IG: calm opens skip less):
# Plink counts down his top 3 wishes for 2027 (#3 -> #1 stamps), each wish = one grey picture painted back, #1 = fireworks burst "HAPPY 2027!",
# then he asks the viewer "What's YOUR wish? Comment it!" (comment ask riding the trend = likeability).
WISH = os.environ.get("WISH", "") == "1"
# 12-30 YEAR format (TrendRundown Dec 29 2026 NYE trends: "2027 I am ready" dim 2026 shot -> golden 2027 shot, "2027 lake jump" stone 2026 sinks /
# gold 2027 rises ~1.5M, "2026 to 2027" six-seven countdown; Volume Dec 29 cross-niche "pin it to a dated window" ("only X days left of...") 8 accounts
# 33x; our IG: grey->colour reveals skip least): grey picture = 2026, colour = 2027. Calm open "Only one day left of 2026...", counter
# "2026 > 2027 N%", last pixels "Twenty-six... twenty-SEVEN!", grey "2026" sinks, gold "HELLO 2027!" + fireworks, ask "What do YOU leave in 2026?".
YEAR = os.environ.get("YEAR", "") == "1"
# 12-30 FUNNEL: the end card shows the game's real first screen (brand/first_screen.png: grey Bakery + "TAP TO PAINT!" + "Free game - no download")
# so a viewer who searches recognises the page and knows it is one tap (works.pp 12-29: 2 new, both left before the first tap).
FIRST_SCREEN = os.environ.get("FIRST_SCREEN", os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand", "first_screen.png"))
WISHES = {18: "A light that never goes grey!", 19: "A parade on boats!", 20: "Candy in EVERY colour!", 21: "Rainbow fish for everyone!",
          22: "The BIGGEST fireworks!", 23: "A drum show with YOU!", 0: "Warm bread for all!", 1: "Flowers everywhere!", 2: "Ice cream every day!",
          3: "A big, big swim!", 4: "Every colour, every day!", 5: "Find out who the Grey is!", 54: "Snow in colour!", 55: "Skate with friends!", 56: "A rainbow tree!"}
VERDICT = {"Bun": "Saves me a seat. Always!", "Petal": "Flowers go BOOM!", "Scoop": "Ice cream hugs!", "Finn": "Swims wide. Pops wide!",
           "Dot": "Paints ANY colour!", "Tock": "Last pixels? His!", "Nickel": "Takes ALL the leftovers.", "Chili": "Spicy! Too spicy!",
           "Gusty": "Whoosh! Never gives up!", "Mags": "Saves every little blob!", "Goldie": "Shiny show-off!", "Shelly": "Slow... but always there.",
           "Dice": "Lucky snowman!", "Revvy": "Fast on ice!", "Penny": "Lights up the tree!"}

def main():
    rec, out, mode, target, hook, first, nb = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
    random.seed(int(sys.argv[8]) if len(sys.argv) > 8 else None)
    ev = json.load(open(os.path.join(rec, "events.json")))["ev"]
    samples = np.array([[e["t"], e["v"]] for e in ev if e["k"] == "left"])
    allsegs = segs_all(ev)
    story = mode == "story"
    if story:                                   # first = story board index (0..5): pick the first clear of each story board
        st_ev = [(e["t"], e["v"]) for e in ev if e["k"] == "story"]
        seen, segs = set(), []
        for s_ in allsegs:
            si_ = max([v for t_, v in st_ev if t_ <= s_["a"]] or [0])
            if first <= si_ < first + nb and si_ not in seen and s_["end"] == "clear": seen.add(si_); segs.append({**s_, "d": si_})
        mode = "story-reveal"
    else:
        k0 = next(i for i, s in enumerate(allsegs) if s["d"] == first)
        segs = allsegs[k0:k0 + nb]
    base = mode.split("-")[-1]
    stare = mode.startswith("stare")
    if base == "reveal": assert all(s["end"] == "clear" for s in segs), "reveal needs cleared boards"
    else: assert segs[-1]["end"] == "lose", "fail needs the last board lost"
    tail = [1.0] * len(segs)
    if base == "fail": tail[-1] = 2.2
    if story: tail = [1.8] * len(segs); tail[-1] = 3.4          # hold the "<resident> joins the parade!" card
    flash = mode.startswith("flash")
    smug = mode.startswith("smug") or stare or flash
    cold = 0.0 if story else 1.5 if flash else 0.0 if smug else 1.6                               # long enough for Plink's opening shout
    raw = sum(s["b"] - s["a"] for s in segs)
    speed = max(1.0, raw / max(1, target - cold - sum(tail)))
    parts, ot = [], 0.0
    pay = segs[-1]["b"]
    if cold: parts.append((ot, pay - cold + .5, pay + .5, 1.0, "cold")); ot += cold
    for s, tl in zip(segs, tail):
        parts.append((ot, s["a"], s["b"], speed, s["d"])); ot += (s["b"] - s["a"]) / speed
        parts.append((ot, s["b"], s["b"] + tl, 1.0, "tail")); ot += tl
    game_dur = ot; dur = ot + ENDCARD
    def src_t(t):
        for o, a, b, sp, _ in parts:
            if t < o + (b - a) / sp + 1e-6: return a + (t - o) * sp
        return parts[-1][2] - .01
    def out_t(st, part):
        o, a, b, sp, _ = part; return o + (st - a) / sp
    # ---- remap game events
    mev = []
    for p in parts:
        o, a, b, sp, _ = p
        for e in ev:
            if a <= e["t"] < b and e["k"] != "left": mev.append({**e, "t": out_t(e["t"], p), "part": p[4]})
    # ---- Plink's cues (out time, text, mood)
    cues = [(0.05, random.choice(LINES["open_" + mode]), "flat" if flash else "smile" if smug else "shock" if mode == "fail" else "hype")]
    if flash: cues.append((cold + .15, random.choice(LINES["boast_" + mode]), "smile"))
    said = set(); first_board = not smug
    for p in parts[(0 if smug else 1):]:
        o, a, b, sp, tag = p
        if tag in ("tail", "cold"): continue
        d = tag
        if smug and o < cold + .5: first_board = False; continue
        cues.append((o + .1, random.choice(LINES["board"]).format(d=d) if first_board else random.choice(LINES["next"]), "hype")); first_board = False
        for e in mev:
            if e["part"] != d: continue
            if e["k"] == "creep" and ("creep", d) not in said: said.add(("creep", d)); cues.append((e["t"], random.choice(LINES["creep"]), "shock"))
            if e["k"] == "combo" and e["v"] >= 40 and ("combo", d) not in said: said.add(("combo", d)); cues.append((e["t"], random.choice(LINES["combo"]), "hype"))
        # last pixels
        for st in np.arange(a, b, .1):
            lf = left_at(samples, st)
            if 0 < lf <= 4: cues.append((out_t(st, p), random.choice(LINES["last"]), "shock")); break
    fin = [e for e in mev if e["k"] in ("clear", "lose") and e["part"] != "cold"][-1]
    for e in mev:
        if e["part"] == "cold": continue
        last = smug and e is fin
        if e["k"] == "clear": cues.append((e["t"] + .05, LINES["end_smug-reveal"][0] if last else random.choice(LINES["clear"]), "smile" if last else "hype"))
        if e["k"] == "lose": cues.append((e["t"] + (.9 if smug else .05), LINES["end_smug-fail"][0] if smug else LINES["lose"][0], "smile" if smug else "shock"))
    if stare:      # silent: only the glance at the last pixels and one deadpan payoff line
        cues = []
        for p in parts:
            o, a, b, sp, tag = p
            if tag in ("tail", "cold"): continue
            for st in np.arange(a, b, .1):
                lf = left_at(samples, st)
                if 0 < lf <= 5: cues.append((out_t(st, p), random.choice(LINES["last_stare"]) if p is parts[-2] else "", "glance")); break
        cues.append((fin["t"] + (.9 if base == "fail" else .35), LINES["end_stare-" + base][0], "flat"))
        cues = [c_ for c_ in cues if c_[0] > 3.2 or c_[1] == ""]
    if story:
        cues = [(0.05, LINES["open_story"][0], "shock")]
        segp = [p for p in parts if p[4] not in ("tail", "cold")]
        for k_, p in enumerate(segp):
            o, a, b, sp, d = p; nm, mem, line = story_row(d)
            if k_: cues.append((o + .1, line, "shock"))
            elif b - a > 0: cues.append((o + 1.6, line, "shock"))
            cues.append((o + (b - a) / sp * .5, random.choice(LINES["mid_story"]), "hype"))
            for st in np.arange(a, b, .1):
                lf = left_at(samples, st)
                if 0 < lf <= 3: cues.append((out_t(st, p), random.choice(LINES["last"]), "shock")); break
            ce = o + (b - a) / sp
            cues.append((ce + .05, random.choice(LINES["clear_story"]), "hype"))
            if p is segp[-1]: cues.append((ce + 1.5, f"{mem} joins the parade!", "smile")); cues.append((ce + 2.9 if len(segp) == 1 else ce + 2.6, LINES["end_story"][0], "flat"))
        if GUESS:                                  # guess-along: no spoilers before the clear, Plink asks viewers to comment
            cues = [(0.05, "What IS this?", "shock")]
            for k_, p in enumerate(segp):
                o, a, b, sp, d = p; nm, mem, line = story_row(d); ce = o + (b - a) / sp
                if k_: cues.append((o + .1, "Next one! Guess!", "hype"))
                cues.append((o + (b - a) / sp * .45, "Guess! Comment it!" if k_ == 0 else "Hmm... a hat?" if d == 54 else "Got it yet?", "hype"))
                for st in np.arange(a, b, .1):
                    lf = left_at(samples, st)
                    if 0 < lf <= 3: cues.append((out_t(st, p), "Last one... come on!", "shock")); break
                cues.append((ce + .05, f"It's {'an' if nm[0] in 'AEIOU' else 'a'} {nm.lower()}!", "hype"))
                if p is segp[-1]: cues.append((ce + 1.5, f"{mem} joins the parade!", "smile")); cues.append((ce + 2.7, "Did you guess it?", "smile"))
        if RANK:
            cues = []; nseg = len(segp)
            for k_, p in enumerate(segp):
                o, a, b, sp, d = p; nm, mem, line = story_row(d); ce = o + (b - a) / sp; r_ = nseg - k_
                cues.append((o + .05, f"Number {r_}... {mem}!" if r_ > 1 else f"Number one... {mem}!", "shock" if r_ == 1 else "hype"))
                cues.append((o + max(1.3, (b - a) / sp * .45), VERDICT.get(mem, "Love this one!"), "smile" if r_ > 1 else "hype"))
                cues.append((ce + .05, "YES! Pop it!" if r_ == 1 else random.choice(["So clean!", "Colour back!"]), "hype"))
            ce_last = segp[-1][0] + (segp[-1][2] - segp[-1][1]) / segp[-1][3]
            cues.append((ce_last + 1.3, "Who is YOUR number one?", "smile"))
        if HOST:
            cues = [(0.05, "Hey! You! Yes, YOU!", "shock")]
            for k_, p in enumerate(segp):
                o, a, b, sp, d = p; nm, mem, line = story_row(d); ce = o + (b - a) / sp
                cues.append((o + (2.5 if k_ == 0 else .1), "Help me! " + line if k_ == 0 else line, "shock"))
                cues.append((o + max(2.2, (b - a) / sp * .5) if k_ else o + max(4.0, (b - a) / sp * .55), "You're doing it!" if k_ == 0 else random.choice(["Faster! You got this!", "Yes! Keep going!"]), "hype"))
                for st in np.arange(a, b, .1):
                    lf = left_at(samples, st)
                    if 0 < lf <= 3: cues.append((out_t(st, p), "Last one... YOU do it!", "shock")); break
                cues.append((ce + .05, "YOU did it!" if k_ == 0 else "Colour back! Thank you!", "hype"))
                if p is segp[-1]: cues.append((ce + 1.4, f"{mem} joins the parade!", "smile")); cues.append((ce + 2.7, "Your turn now!", "hype"))
        if NY:
            cues = [(0.05, "New Year is coming...", "smile")]
            for k_, p in enumerate(segp):
                o, a, b, sp, d = p; nm, mem, line = story_row(d); ce = o + (b - a) / sp; lastp = p is segp[-1]
                cues.append((o + (1.9 if k_ == 0 else .1), "But my fireworks are GREY!" if (lastp and d == 22) else line, "shock"))
                cues.append((o + max(2.0, (b - a) / sp * .5) if k_ else o + max(3.6, (b - a) / sp * .55), "Help me! Paint it!" if k_ == 0 else random.choice(["Faster! New Year!", "Yes! Keep going!"]), "hype"))
                for st in np.arange(a, b, .1):
                    lf = left_at(samples, st)
                    if 0 < lf <= 4: cues.append((out_t(st, p) - (.9 if lastp else 0), "Three... two... one..." if lastp else "Last one!", "shock")); break
                cues.append((ce + .05, "HAPPY NEW YEAR!" if lastp else "Colour back!", "hype"))
                if lastp: cues.append((ce + 1.6, f"{mem} joins the parade!", "smile"))
        if WISH:
            nseg = len(segp); cues = [(0.05, "My wishes for 2027...", "smile")] if nseg > 1 else []
            for k_, p in enumerate(segp):
                o, a, b, sp, d = p; nm, mem, line = story_row(d); ce = o + (b - a) / sp; r_ = nseg - k_; lastp = p is segp[-1]
                cues.append((o + (2.0 if k_ == 0 and nseg > 1 else .05), f"Wish number {r_}..." if r_ > 1 else "My number one wish...", "smile" if r_ > 1 else "shock"))
                cues.append((o + (max(3.6, (b - a) / sp * .45) if k_ == 0 and nseg > 1 else 1.4 if lastp else max(1.4, (b - a) / sp * .4)), WISHES.get(d, "Colour for everyone!"), "hype"))
                for st in np.arange(a, b, .1):
                    lf = left_at(samples, st)
                    if 0 < lf <= 4: cues.append((out_t(st, p) - (.9 if lastp else 0), "Three... two... one..." if lastp else "Last one!", "shock")); break
                cues.append((ce + .05, "HAPPY 2027!" if lastp else random.choice(["Wish granted!", "Colour back!"]), "hype"))
            cues.append((ce + 1.5, "What's YOUR wish? Comment it!", "smile"))
        if YEAR:
            nseg = len(segp); cues = [(0.05, "Only one day left of 2026...", "smile")] if nseg > 1 else [(0.05, "Last picture of 2026!", "shock")]
            for k_, p in enumerate(segp):
                o, a, b, sp, d = p; nm, mem, line = story_row(d); ce = o + (b - a) / sp; lastp = p is segp[-1]
                cues.append((o + (2.4 if k_ == 0 and nseg > 1 else 1.6 if k_ == 0 else .1), "Bye bye, grey 2026!" if k_ == 0 else line, "shock" if k_ else "hype"))
                cues.append((o + (max(4.4, (b - a) / sp * .55) if k_ == 0 and nseg > 1 else max(1.8, (b - a) / sp * .45)), "Help me! Paint it!" if k_ == 0 else random.choice(["Colour for 2027!", "Yes! Keep going!"]), "hype"))
                for st in np.arange(a, b, .1):
                    lf = left_at(samples, st)
                    if 0 < lf <= 4: cues.append((out_t(st, p) - (1.2 if lastp else 0), "Twenty-six... twenty-SEVEN!" if lastp else "Last one!", "shock")); break
                cues.append((ce + .05, "HELLO 2027!" if lastp else random.choice(["Colour back!", "So clean!"]), "hype"))
            cues.append((ce + 1.6, "What do YOU leave in 2026? Comment it!", "smile"))
    if ENDCARD: cues.append((game_dur + .15, "Play with me! Search Paint Parade!" if (HOST or NY or WISH or YEAR) else LINES["endcard"][0], "hype"))
    cues.sort()
    cache = os.path.join(HERE, ".voice_cache"); kept, busy = [], -1
    prio = lambda txt: txt.startswith("Number ") or txt in VERDICT.values() or txt == "Who is YOUR number one?" or txt.startswith("It's a") or txt == "Did you guess it?" or txt in ("HELLO 2027!", "Twenty-six... twenty-SEVEN!", "What do YOU leave in 2026? Comment it!", "Only one day left of 2026...", "Last picture of 2026!", "Bye bye, grey 2026!", "HAPPY 2027!", "What's YOUR wish? Comment it!", "My wishes for 2027...", "My number one wish...") or txt.startswith("Wish number") or txt in WISHES.values() or txt in ("HAPPY NEW YEAR!", "Three... two... one...", "Paint with me this year!", "New Year is coming...", "Your turn now!", "YOU did it!", "Hey! You! Yes, YOU!", "Play with me! Search Paint Parade!") or txt in LINES["endcard"] or "joins the parade" in txt or txt in LINES["end_story"] or txt.startswith("...") or any(txt in LINES[k] for k in ("clear", "lose", "end_smug-fail", "end_smug-reveal")) or txt.startswith("Nooo")
    for t, txt, mood in cues:
        if not txt: kept.append((t, txt, mood, np.zeros(1, np.float32), 1.2)); continue     # silent reaction (glance only)
        x = say_wav(txt, cache); ln = len(x) / SR
        if t >= busy + .15 or prio(txt):
            if kept and t < busy and prio(txt): kept[-1] = (*kept[-1][:4], t - kept[-1][0])   # cut the previous line short for the payoff
            kept.append((t, txt, mood, x, ln)); busy = t + ln
    # ---- audio: game soundtrack ducked under Plink's voice
    music = cut.soundtrack([e for e in mev if e["k"] in ("p", "clear", "board", "legendary")], dur)[: int(dur * SR)] * .55
    voice = np.zeros_like(music); duck = np.ones_like(music)
    for t, txt, mood, x, ln in kept:
        i = int(t * SR); n = min(len(x), int(ln * SR), len(voice) - i)
        if n <= 0: continue
        voice[i:i + n] += x[:n]
        duck[max(0, i - 2400):i + n + 4800] = .45
    duck = np.convolve(duck, np.ones(2400) / 2400, mode="same")
    mix = music * duck + voice
    mix = mix / max(1e-6, np.abs(mix).max()) * .89
    tmp = tempfile.mkdtemp(); aw = os.path.join(tmp, "a.wav")
    with wave.open(aw, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    # ---- top band (hook + counter) and Plink overlay, streamed as one RGBA layer
    f_hook = ImageFont.truetype(FONT, 60); f_num = ImageFont.truetype(FONT, 72); f_small = ImageFont.truetype(FONT, 34)
    f_bub = ImageFont.truetype(FONT, 66); f_tag = ImageFont.truetype(FONT, 34)
    f_end = ImageFont.truetype(FONT, 132); f_mid = ImageFont.truetype(FONT, 96); f_small2 = ImageFont.truetype(FONT, 50)
    dd = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    f_num = ImageFont.truetype(FONT, 64) if story else f_num
    while dd.textlength(hook, font=f_hook) > W * .92: f_hook = ImageFont.truetype(FONT, f_hook.size - 4)
    R = 132 if stare else 104; SPR = {m: sprite(R, m) for m in ("hype", "shock", "smile", "flat", "glance")}
    cap = os.environ.get("STARE_CAP", "")
    fs_img = None
    if FIRST_SCREEN and os.path.exists(FIRST_SCREEN):
        fs_img = Image.open(FIRST_SCREEN).convert("RGBA"); fs_img = fs_img.resize((250, int(250 * fs_img.size[1] / fs_img.size[0])), Image.LANCZOS)
    f_cap = ImageFont.truetype(FONT, 92)
    cap_lines = []
    if cap:
        words, ln_ = cap.split(), ""
        for w_ in words:
            if dd.textlength((ln_ + " " + w_).strip(), font=f_cap) > W * .86: cap_lines.append(ln_); ln_ = w_
            else: ln_ = (ln_ + " " + w_).strip()
        cap_lines.append(ln_)
    segq = [p for p in parts if p[4] not in ("tail", "cold")]; fin_t = segq[-1][0] + (segq[-1][2] - segq[-1][1]) / segq[-1][3]
    totals = {p[0]: max(left_at(samples, p[1]), left_at(samples, p[1] + .3)) for p in parts if p[4] not in ("tail", "cold")}
    lay = os.path.join(tmp, "layer.mov")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                           "-c:v", "qtrle", lay], stdin=subprocess.PIPE)
    nfr = int(dur * 30); total = list(totals.values())[0]
    for fi in range(nfr):
        t = fi / 30; st = src_t(t)
        for o, v in totals.items():
            if t >= o: total = v
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        # band
        d.rectangle((0, 0, W, TOP), fill=BG + (255,))
        d.text(((W - d.textlength(hook, font=f_hook)) / 2, 8), hook, font=f_hook, fill=(255, 255, 255), stroke_width=5, stroke_fill=(20, 10, 26))
        lf = left_at(samples, st)
        lost = base == "fail" and (t < cold or (st >= segs[-1]["b"] - .05 and abs(st - segs[-1]["b"]) < 3))   # fail opens on GAME OVER + Plink's scream
        cleared = (not lost) and any(s["end"] == "clear" and s["b"] - .05 <= st <= s["b"] + (3.6 if story else 1.1) for s in segs)
        txt = "GAME OVER" if lost else "CLEAR!" if cleared else f"{lf} pixel{'' if lf == 1 else 's'} left"
        if story:
            cs = next((p for p in parts if p[4] not in ("tail", "cold") and p[0] <= t), None)
            cur_seg = [p for p in parts if p[4] not in ("tail", "cold") and p[0] <= t]
            nm = story_row(cur_seg[-1][4])[0] if cur_seg else story_row(segs[0]["d"])[0]
            txt = f"{nm}: COLOUR BACK!" if cleared else f"{nm}: {lf} grey left"
            if RANK:
                r_ = len(segs) - max(0, len(cur_seg) - 1); mem_ = story_row(cur_seg[-1][4] if cur_seg else segs[0]["d"])[1]
                txt = f"#{r_}  {mem_.upper()}" + ("  COLOUR BACK!" if cleared else f"  {int(100 * max(0, min(1, 1 - lf / max(1, total))))}%")
            if WISH:
                r_ = len(segs) - max(0, len(cur_seg) - 1)
                txt = f"WISH #{r_}" + ("  GRANTED!" if cleared else f"  {int(100 * max(0, min(1, 1 - lf / max(1, total))))}% colour")
            if YEAR: txt = ("2027: COLOUR BACK!" if cleared else f"2026 > 2027   {int(100 * max(0, min(1, 1 - lf / max(1, total))))}% colour")
            if GUESS: txt = f"IT'S {'AN' if nm[0] in 'AEIOU' else 'A'} {nm}!" if cleared else f"WHAT IS IT?  {int(100 * max(0, min(1, 1 - lf / max(1, total))))}% colour"
        fn_ = f_num
        while d.textlength(txt, font=fn_) > W * .94: fn_ = ImageFont.truetype(FONT, fn_.size - 4)
        col = (255, 90, 100) if lost else (120, 255, 140) if cleared else (255, 210, 63)
        d.text(((W - d.textlength(txt, font=fn_)) / 2, 74), txt, font=fn_, fill=col, stroke_width=5, stroke_fill=(20, 10, 26))
        frac = 1 if cleared else max(0, min(1, 1 - lf / max(1, total)))
        d.rounded_rectangle((90, 178, W - 90, 196), 11, fill=(80, 60, 95)); d.rounded_rectangle((90, 178, 90 + int((W - 180) * frac), 196), 11, fill=col)
        d.text(((W - d.textlength(cut.FOOTER, font=f_small)) / 2, 204), cut.FOOTER, font=f_small, fill=(255, 210, 63), stroke_width=3, stroke_fill=(20, 10, 26))
        if GUESS and story and not cleared:     # hide the in-game board name (header, top right) = no spoiler
            sx, sy = GW / 720, GH / 1280
            d.rectangle((GX + int(470 * sx), TOP + int(78 * sy), GX + int(712 * sx), TOP + int(122 * sy)), fill=(224, 245, 232, 255))
        # Plink: current cue
        cur = None
        for c_ in kept:
            if c_[0] <= t < c_[0] + max(1.1, c_[4] + .35): cur = c_
        mood = cur[2] if cur else (("flat") if stare else "hype" if cleared else "shock" if lost else "smile")
        talk = cur is not None and bool(cur[1]) and t < cur[0] + cur[4]
        sp = SPR[mood]
        sq = 1 + (.07 * math.sin(t * 28) if talk else .02 * math.sin(t * 4))
        hop = abs(math.sin(t * (9 if talk else 3))) * (22 if talk else 6)
        if cur and t - cur[0] < .25: hop += (1 - (t - cur[0]) / .25) * 40     # jump on every new line
        sw, sh = sp.size[0], int(sp.size[1] * sq)
        spr = sp.resize((sw, sh), Image.LANCZOS)
        if stare: hop = (abs(math.sin(t * 9)) * 14 if talk else 0) + (18 * max(0, 1 - (t - cur[0]) / .2) if cur and cur[1] else 0)
        # 12-22 safe zone (PixelPlot: keep the bottom 25% and right column clear - TikTok/Reels UI covers them): Plink sits left, feet at 76% height
        FEET = int(H * .76)
        px, py = -int(R * .2), FEET - sh + int(R * .35) - int(hop)
        im.alpha_composite(spr, (px, py))
        d.text((int(R * .55), FEET + int(R * .1)), "PLINK", font=f_tag, fill=(255, 210, 63), stroke_width=4, stroke_fill=(20, 10, 26))
        if cap_lines and t < 3.3:
            a_ = int(255 * min(1, (3.3 - t) / .25))
            y0 = int(H * .40) - len(cap_lines) * 55
            for k_, l_ in enumerate(cap_lines):
                d.text(((W - d.textlength(l_, font=f_cap)) / 2, y0 + k_ * 112), l_, font=f_cap, fill=(255, 255, 255, a_), stroke_width=9, stroke_fill=(20, 10, 26, a_))
        if (RANK or WISH) and story:                        # big "#N" stamp for the first 0.9 s of each member
            sp_l = [p for p in parts if p[4] not in ("tail", "cold") and p[0] <= t]
            if sp_l and t - sp_l[-1][0] < .9 and t < game_dur and not (WISH and cap_lines and t < 3.4):
                r_ = len(segs) - (len(sp_l) - 1); a_ = int(255 * min(1, (.9 - (t - sp_l[-1][0])) / .2)); stamp = f"#{r_}"
                fs_ = ImageFont.truetype(FONT, 300 if r_ > 1 else 340)
                d.text(((W - d.textlength(stamp, font=fs_)) / 2, int(H * .30)), stamp, font=fs_, fill=((255, 210, 63) if r_ == 1 else (255, 255, 255)) + (a_,), stroke_width=14, stroke_fill=(20, 10, 26, a_))
        if (NY or WISH or YEAR) and story and fin_t <= t < min(game_dur, fin_t + 3.4):   # fireworks burst over the board on the final clear
            for bk in range(5):
                t0 = fin_t + bk * .45
                if not (t0 <= t < t0 + 1.4): continue
                rnd = random.Random(bk * 7 + 3); cx_, cy_ = rnd.randint(200, W - 200), rnd.randint(TOP + 120, int(H * .55))
                prog = (t - t0) / 1.4; rad = 60 + 300 * (1 - (1 - prog) ** 2); al = int(255 * (1 - prog))
                colr = [(255, 90, 100), (255, 210, 63), (120, 255, 140), (120, 180, 255), (255, 130, 220)][bk]
                for j in range(18):
                    ang = j / 18 * 6.283; x_, y_ = cx_ + math.cos(ang) * rad, cy_ + math.sin(ang) * rad + 40 * prog * prog
                    d.ellipse((x_ - 11, y_ - 11, x_ + 11, y_ + 11), fill=colr + (al,))
            if t < fin_t + 2.6:
                if YEAR and t < fin_t + .6:       # "2027 lake jump": the grey 2026 sinks, then gold HELLO 2027 rises
                    f26 = ImageFont.truetype(FONT, 260); pr_ = (t - fin_t) / .6; a6 = int(255 * (1 - pr_))
                    d.text(((W - d.textlength("2026", font=f26)) / 2, int(H * .30 + 260 * pr_ * pr_)), "2026", font=f26, fill=(150, 150, 160, a6), stroke_width=12, stroke_fill=(20, 10, 26, a6))
                ny_ = "HELLO 2027!" if YEAR else "HAPPY 2027!" if WISH else "HAPPY NEW YEAR!"; fny = ImageFont.truetype(FONT, 120); t_ny = fin_t + (.6 if YEAR else 0); a_ = int(255 * max(0, min(1, (t - t_ny) / .15)))
                while d.textlength(ny_, font=fny) > W * .92: fny = ImageFont.truetype(FONT, fny.size - 6)
                if t >= t_ny: d.text(((W - d.textlength(ny_, font=fny)) / 2, int(H * .36)), ny_, font=fny, fill=(255, 210, 63, a_), stroke_width=12, stroke_fill=(20, 10, 26, a_))
        if cur and cur[1]:
            bt = cur[1]; fb = f_bub
            while d.textlength(bt, font=fb) > (800 if bt in LINES["endcard"] or bt.startswith("Play with me") else 640): fb = ImageFont.truetype(FONT, fb.size - 4)
            tw = d.textlength(bt, font=fb); bw, bh = tw + 70, fb.size + 50
            bx, by = int(R * 1.6), FEET - int(R * 2.3) - bh
            pop = min(1, (t - cur[0]) / .12)
            if pop > .3:
                d.rounded_rectangle((bx, by, bx + bw, by + bh), 34, fill=(255, 255, 255, 245), outline=(20, 10, 26, 255), width=6)
                d.polygon([(bx + 40, by + bh - 3), (bx + 110, by + bh - 3), (bx - 30, by + bh + 70)], fill=(255, 255, 255, 245))
                d.line([(bx + 110, by + bh), (bx - 30, by + bh + 70), (bx + 40, by + bh)], fill=(20, 10, 26, 255), width=6)
                d.text((bx + 35, by + 18), bt, font=fb, fill=(255, 60, 90) if cur[2] == "shock" else (40, 20, 50))
        if flash and cold <= t < cold + 1.3:      # "10 SECONDS EARLIER" card
            el = "10 SECONDS EARLIER"; a_ = int(255 * min(1, (cold + 1.3 - t) / .2))
            d.rectangle((0, int(H * .36), W, int(H * .36) + 150), fill=(20, 10, 26, int(a_ * .8)))
            d.text(((W - d.textlength(el, font=f_cap)) / 2, int(H * .36) + 18), el, font=f_cap, fill=(255, 210, 63, a_))
        if t >= game_dur:                         # funnel end card: game name + what to search, Plink inviting
            a_ = int(255 * min(1, (t - game_dur) / .2))
            d.rectangle((0, TOP, W, H), fill=BG + (a_,))
            for txt_, fnt, y_, colr in (("PAINT PARADE", f_end, int(H * .27), (255, 210, 63)), ("free browser game · no ads", f_small2, int(H * .27) + 150, (255, 255, 255)),
                                        ("search:", f_small2, int(H * .40), (200, 190, 220)), ('"paint parade game"', f_mid, int(H * .40) + 66, (255, 255, 255)),
                                        ("ranta46.github.io/paintparade", f_small2, int(H * .40) + 190, (255, 210, 63))):
                if txt_ == '"paint parade game"' or (fs_img is not None and txt_.startswith("ranta46")): continue
                d.text(((W - d.textlength(txt_, font=fnt)) / 2, y_), txt_, font=fnt, fill=colr + (a_,), stroke_width=6, stroke_fill=(20, 10, 26, a_))
            # 12-25 FUNNEL: a phone search bar types "paint parade game" letter by letter, then a finger taps search (show the action, not just the words)
            q = "paint parade game"; k_ = int(min(len(q), max(0, (t - game_dur - .2) / 1.3 * len(q))))
            sy0 = int(H * .40) + 62; d.rounded_rectangle((70, sy0, W - 70, sy0 + 112), 56, fill=(255, 255, 255, a_), outline=(255, 210, 63, a_), width=6)
            d.ellipse((104, sy0 + 30, 146, sy0 + 72), outline=(120, 110, 140, a_), width=6); d.line((140, sy0 + 66, 160, sy0 + 86), fill=(120, 110, 140, a_), width=7)
            fq = ImageFont.truetype(FONT, 64); d.text((184, sy0 + 20), q[:k_] + ("|" if int(t * 4) % 2 else ""), font=fq, fill=(40, 20, 50, a_))
            if k_ >= len(q):
                fx, fy = W - 190, sy0 + 70 + int(12 * abs(math.sin(t * 10)))
                d.ellipse((fx, fy, fx + 70, fy + 70), fill=(255, 210, 63, 200), outline=(20, 10, 26, 255), width=5)
            if fs_img is not None and t >= game_dur + .5:      # 12-30 FUNNEL: "this is what you will see" = the real first screen, pops in
                sc_ = min(1, (t - game_dur - .5) / .2); tw_, th_ = int(fs_img.size[0] * sc_), int(fs_img.size[1] * sc_)
                if tw_ > 4:
                    th_img = fs_img.resize((tw_, th_)); x0_, y0_ = (W - tw_) // 2 + 60, int(H * .515)
                    d.rounded_rectangle((x0_ - 8, y0_ - 8, x0_ + tw_ + 8, y0_ + th_ + 8), 22, fill=(255, 210, 63, 255)); im.alpha_composite(th_img, (x0_, y0_))
                    if sc_ >= 1:
                        lb = "1 tap. No download."; fl_ = ImageFont.truetype(FONT, 44)
                        d.text(((W - d.textlength(lb, font=fl_)) / 2 + 60, y0_ + th_ + 16), lb, font=fl_, fill=(255, 255, 255), stroke_width=5, stroke_fill=(20, 10, 26))
            im.alpha_composite(spr, (px, py))
            d.text((int(R * .55), FEET + int(R * .1)), "PLINK", font=f_tag, fill=(255, 210, 63), stroke_width=4, stroke_fill=(20, 10, 26))
            if cur and cur[1] and fs_img is None:
                d.rounded_rectangle((bx, by, bx + bw, by + bh), 34, fill=(255, 255, 255, 245), outline=(20, 10, 26, 255), width=6)
                d.text((bx + 35, by + 18), bt, font=fb, fill=(40, 20, 50))
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait()
    fit = f"fps=30,scale={GW}:{GH}:flags=lanczos,pad={W}:{H}:{GX}:{TOP}:color=0x2c1d36,setsar=1"
    n = len(parts); flt = f"[0:v]split={n}" + "".join(f"[s{i}]" for i in range(n)) + ";"
    for i, (o, a, b, sp_, _) in enumerate(parts): flt += f"[s{i}]trim={a:.3f}:{b:.3f},setpts=(PTS-STARTPTS)/{sp_:.4f},{fit}[p{i}];"
    flt += "".join(f"[p{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,tpad=stop_mode=clone:stop_duration={ENDCARD + .5:.2f}[g];[g][1:v]overlay=0:0,format=yuv420p[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(rec, "session.webm"), "-i", lay, "-i", aw, "-filter_complex", flt,
                    "-map", "[v]", "-map", "2:a", "-t", f"{dur:.2f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(json.dumps({"out": out, "dur": round(dur, 2), "speed": round(speed, 2), "boards": [s["d"] for s in segs],
                      "lines": [(round(c[0], 2), c[1]) for c in kept]}))

if __name__ == "__main__":
    main()
