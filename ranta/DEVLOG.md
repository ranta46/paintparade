# Ranta's Lantern House - dev log

## 2026-12-23 - M1 playable slice
Built: ranta/index.html (one file, no CDN, offline, portrait 390-wide logical canvas, ~40 KB).
- Title -> 4-panel intro ("Who took the town's lights?") -> puzzle 1 straight away (no house first, to shorten open -> first win).
- 10 light-path puzzles (tap to turn tiles; snow blocks; candle = fixed lit tile). Levels are generated from fixed seeds (solvable by construction, 3x3 -> 5x6). Puzzle 1 = 1 tap with a pointing cue.
- Win = THE SHARE: spark runs the path, Ranta's flame dips to 0.32 and returns at 1.35, 2-note ting, "Glow on.", friend warms (icy -> colour), hops; card with a tiny joke.
- 10 cold friends (cozy things with faces, per CANON partner rule) move onto the Lantern House shelves; tap a friend = hop, tap Ranta = bounce, long-press Ranta = hug (comes closer).
- Chapter 1 end (after friend 5): Hoshi sees a big gray bag full of lights -> chapter-1-done, then a one-time Starter Pack fake door.
- Hint: 1 free hint per puzzle; the 2nd press shows "watch a video for hints - coming soon" (hint-want, ad-want-hint).
- Shop (fake door, honest "coming soon"): Starter $0.99, Chapter Pass $2.99, Thank-you $4.99 -> shop-open, offer-view/tap, buy-intent, price-tier.
- After all 10: "I want more friends now!" -> extra-want.
- Save: localStorage rl1. Tracking: abacus tremenvr-play rl.v1.* (skipped on localhost/file). Collector: TremenVR/tools/vr_collect.py "rl".
Tested (Playwright, chromium): 390x844 and 1280x720, bot taps every puzzle 1-10 to a win (taps 1,4,6,6,6,7,9,16,13,20), chapter end, offers, hint modal, house taps, reload keeps 10 friends/30 stars; 0 console errors. Fixed after screenshots: house title overlapped the shelf on short screens; "Tap to go on" unreadable on snow.
Next: M2 away loop (a new cold friend waits at the door each day + daily no-pressure gift that raises a friend's bond, no decay - Hello Kitty Island Adventure lesson), share card of the house, then check the first play data funnel.

## 2026-12-24 - M2 step 1: away loop (daily gift + visitor at the door) + share card
Built (index.html, still one file, offline, no CDN):
- Daily gift (Hello Kitty Island Adventure lesson, no decay/no streaks): a gift box by Ranta once a day -> "Tap a friend to give the gift" -> THE SHARE in the house (Ranta's flame dips to 0.32, a spark flies to the friend, comes back 1.35) -> friend hops, hearts rise, bond +1 (max 5, hearts shown under each friend). Bond 3 opens a one-line memory per friend; bond 5 = "Best friends!". Events gift-open, gift-give, bond-3, bond-5.
- Visitor at the door (Neko Atsume lesson): from day 2 (or after all 10 on day 1) a "Knock!" button wobbles; a helped friend "played in the snow" and is cold again -> a new date-seeded 4x5 light puzzle (different every day) -> +2 stars, +1 bond. Events door-open, door-start, door-done.
- After both: "Tomorrow: a new gift and a visitor." (D1 hook). Day-1 players are not distracted from puzzles 1-10 (no door before all 10).
- Share card: 1080x1350 PNG of the house (Ranta + friends + hearts) + "My Lantern House: N friends" + play URL (?s=share); Web Share with file on phones, download fallback. Events share-tap, share-done, src-share.
- Collector: rl events above added to TremenVR/tools/vr_collect.py.
Tested (Playwright chromium, 390x844 + 1280x720): returning player (all 10, yesterday) -> gift -> bond 2->3 + memory card -> door puzzle solved by bot -> both buttons gone, stars 30->32, tomorrow tip -> share PNG downloaded; fresh day-1 player plays puzzles 1-10 + chapter 1 (all won), door hidden until 10 done; 0 console errors. Fixed after screenshots: share card first stretched and cut Ranta off -> now crops window..floor at true aspect with Ranta in it; door card text.
Data: play_data 12-23 rl = open 1, day 2 (src ig 1, th 1) - too little for funnel work yet.
Next: M3 start - chapter 2 (5 new cold friends + Hoshi clue scene) and a cosmetics shop with stars (scarf colours for Ranta's house, not Ranta's body per CANON); check funnel when opens > 20.
