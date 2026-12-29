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

## 2026-12-24 (run 2) - M3 step 1: Chapter 2 "The little lights" + Star Shop (house decor)
Built (index.html, one file, offline, ~51 KB):
- Chapter 2 unlocks after 10 friends + chapter 1: house button "Chapter 2: The little lights" -> 2-panel scene (Hoshi finds a trail of little lights in the snow) -> puzzles 11-15.
- New beat for chapter 2 (Poppy Playtime lesson: each chapter adds one NEW thing): ICE tiles - an iced tile blocks the light; tap once to melt it (crack sparkle + chime), then turn it. Hint also melts ice.
- 5 new cold friends (cozy things, CANON partner rule): Sock, Bauble, Bun, Slipper, Music Box (notes float when warm) + bond memories; the shelf gets a 3rd row (smaller friends on short screens).
- Chapter 2 end: 3-panel scene - the path goes to the old clock tower; a small dark someone sits with the gray bag... "Is it... crying?" (sets up a sharing ending, not a fight - CANON). Then "Chapter 3 is coming soon" + extra-want.
- Star Shop (first star sink, Finch lesson): Warm rug 10, String lights 20, Little tree 30 - drawn in the house (Ranta's body unchanged per CANON). Paid fake door moved behind "More (coming soon)". Starter Pack text changed from "red scarf for Ranta" to "cozy house set" (CANON: no accessories on Ranta).
- Events: puzzle-11..15-start/done, ch2-start, chapter-2-done, ice-melt, deco-buy-rug/lights/tree, paid-shop-open, offer-pop (shop-open now = star shop open). Added to TremenVR/tools/vr_collect.py.
Tested (Playwright chromium, 390x844 + 1280x720 + 360x600): returning player (10 friends) -> ch2 scene -> bot solved puzzles 11-15 (taps 8,12,19,17,22) -> ch2 end scene -> more modal -> bought rug + lights -> reload keeps 15 friends; fresh player still gets intro + 10-slot house; 0 console errors. Fixed after screenshots: tower-scene figures overlapped the caption.
Data: rl open 1 (12-23) - still too little for funnel work.
Next: Finch-style "light walk" after the daily gift (Ranta returns with a story line/shard next day), chapter 3 (clock tower: share light with the lonely one), check funnel when opens > 20.

## 2026-12-24 (run 3) - M3 step 2: Chapter 3 "The clock tower" (story mystery solved by sharing)
Built (index.html, one file, offline):
- After chapter 2: house button "Chapter 3: The clock tower" -> 2-panel scene (climb; dark inside, gears) -> puzzles 16-20.
- New beat (one new thing per chapter): DARK TOWER tiles - a tile is hidden ("?") until the light reaches next to it; taps on hidden tiles only buzz. Light literally shows the way (CANON: light = help).
- 5 new friends: Clock, Book, Key, Pinecone + Dusk (a small lonely shadow). Before puzzle 20: 3-panel meet scene ("Dusk is cold and alone. So it took the lights." / "Ranta does not get angry. Ranta comes closer.") -> puzzle 20 sends light to Dusk (sharing, never fighting - CANON).
- Chapter 3 end: Dusk opens the gray bag, lights fly home, town lit; new open mystery: "But far away, one big star is going out..." (Hoshi's home, chapter 4 hook) -> "I want Chapter 4 now!" (extra-want).
- House: 4 shelf rows (20 friends, smaller on short screens), town in the window is lit after chapter 3. Bond memories for the 5 new friends.
- Events: puzzle-16..20-start/done, ch3-start, dusk-meet, chapter-3-done, dark-reveal (added to TremenVR/tools/vr_collect.py).
- Strategy case #19 Unpacking (story told by objects, no words; one GIF found its publisher).
Tested (Playwright chromium, 390x844 + 1280x720 + 360x600): returning player (15 friends, ch2 done) -> ch3 scenes -> bot solved 16-20 in path order through the dark (taps 10,10,13,20,23) -> Dusk scene -> ch3 end -> 20 friends, reload keeps 20; fresh player still gets intro -> puzzle 1 with 10 slots; 0 console errors. Fixed after screenshots: Dusk was dark-on-dark (lighter body + cool glow), "Glow on." cut off at the top on short screens, "Tomorrow" tip overlapped the buttons at 360x600 (hidden on short screens, moved below the rug).
Data: rl only open 1 (12-23) - too little for funnel work.
Next: Finch-style "light walk" after the daily gift (Ranta comes back next day with a story line), a 3-5 s "house lights up" clip/GIF share for chapter ends (Unpacking lesson), chapter 4 (Hoshi's star). Check funnel when opens > 20.

## 2026-12-24 (run 4) - "Send a little light" gift link (Sky lesson: the share is a gift)
Built (index.html, one file, offline):
- Share button now opens "Share the light": (1) Send a little light -> Web Share (or copy link) of ?s=gift&g=<your best-bond friend>; Ranta's flame dips and a spark flies out of the window, "When you share light, it comes back." (2) Save a picture of my house (old share card).
- After the daily gift modal: "Send a little light to a friend" (the in-game share leads to a real-world share, same theme as CANON).
- Receiving a gift link: new players see a glowing Light Jar "For you!" on the title, then "A little light for you! <Friend> says hi! +5 stars and a Light Jar"; returning players get the card in the house. Once per player (S.gotGift), URL cleaned after. Light Jar glows on the window sill (gift-only decor). Sender gets no reward (Sky: buying/sending to give, not to farm).
- Paid fake door: "Gift a Chapter" $1.99 (give the next chapter to a friend) to measure gift-want vs buy-want.
- Modals now scroll when taller than the screen (shop was cut off at 360x600).
- Events: send-menu, light-send-tap, light-send-done, light-send-copy, gift-recv, src-gift, offer-view/tap/buy-intent-giftpass, price-2-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #22 Sky: Children of the Light (40-50% of season passes gifted; ~22% of revenue is gifts).
Tested (Playwright chromium, 390x844 + 1280x720 + 360x600): fresh player via gift link -> jar on title -> gift card -> +5 stars, jar -> intro -> bot solved puzzle 1 -> house shows jar; reopening the link gives nothing twice; returning player: share menu -> Web Share stub got the right text/url -> spark + sent card; daily gift -> modal with send button; clipboard fallback copies text+link; Gift a Chapter intent saved; returning player receiving ?g=5 gets +5 and jar; bad ?g=99 ignored; 0 console errors. Fixed after screenshots: title jar was hidden behind Ranta (moved to the side with "For you!"), shop cut off on short screens.
Data: rl still only open 1 (12-23) - too little for funnel work.
Next: Finch-style light walk (Ranta comes back next day with a story line), chapter 4 "Hoshi's star", watch src-gift / light-send-done vs share-done.

## 2026-12-24 (run 5) - Light walk + Ranta's diary (Tsuki Adventure / Finch lesson: the character lives its own life)
Built (index.html, one file, offline):
- After the daily gift, a "Walk" button appears. "A light walk" modal -> Ranta floats up out of the window; the floor is empty, a tiny light moves along the window town, tip "Ranta is on a light walk. Back in 2 h."
- Ranta comes back after 2 hours or on the next day (D1 reason to return), with a paper page next to it: "New page!" -> "Ranta is back!" diary page (simple English story of who Ranta helped on the walk) + 3 stars. One walk per day, 12 pages; pages 5 and 10 show the dim far star (chapter 4 hook).
- "Diary" button in the house lists the pages (collection, Unpacking/Tsuki diary idea). Starting any puzzle (help / visitor / again) calls Ranta home early, so the game never blocks play.
- Events: walk-offer, walk-start, walk-back, walk-back-later (came back on a later day), walk-cut, diary-open, walk-page-1..12 (added to TremenVR/tools/vr_collect.py).
- Strategy case #24 Tsuki Adventure (trips take hours, comes home alone, diary pages; opt-in ads only; grind-slow prices were the complaint).
Tested (Playwright chromium, 390x844 + 1280x720 + 360x600): returning player -> gift -> walk -> leaving animation -> walking state (friends still tappable) -> time jump -> back -> claim (+3, page 1) -> diary -> no 2nd walk same day; walk from yesterday comes back; walk cut by "Again" comes back on return; diary 3 pages; fresh player still gets the intro; 0 console errors. Fixed after screenshots: "Ranta is back!" button wrapped -> "New page!", "2 h 0 min" -> "2 h", one-line tip on short screens, brighter window light.
Data: rl still only open 1 (12-23) - too little for funnel work.
Next: chapter 4 "Hoshi's star" (new beat), short "house lights up" clip for chapter ends; check funnel when opens > 20.

## 2026-12-24 (run 6) - M3 step 3: Chapter 4 "Hoshi's star" + chapter-end Chapter Pass offer (Monument Valley lesson)
Built (index.html, one file, offline):
- After chapter 3 the house button / end modal now opens "Chapter 4: Hoshi's star" (was "coming soon"): 3-panel scene (the big star is Hoshi's home; its light is going out; "Let's make a road of light to the star!") -> puzzles 21-25.
- New beat (one new thing per chapter): STAR PAIRS - two path tiles with the same coloured star turn together (1-3 pairs per board, gold/blue/pink). Built solvable: both tiles of a pair need the same number of taps; the hint turns the pair together; the "already solved" guard skips paired tiles.
- 5 new cozy friends (CANON partner rule): Candy Cane, Snow Boot, Wool Hat, Jam Jar + Big Star (Hoshi's home, puzzle 25 "Send your light to the Big Star"); bond memories; house shelf has 5 rows (smaller friends), a bright star appears in the window after chapter 4.
- Chapter 4 end: 3-panel scene (light goes up, Ranta's flame dips to 0.32 and comes back 1.35; the big star shines, Hoshi bounces; "Then a little letter falls from the sky..." = chapter 5 hook). End modal: "Play Chapter 5 first" (Chapter Pass $2.99 fake door, honest coming soon) + "I want Chapter 5 now!" - the paid chapter offer sits exactly at the chapter end, for finishers (Monument Valley: 24% bought the $1.99 chapter pack, half of buyers finished).
- Gift links now accept friends 0-24.
- Events: puzzle-21..25-start/done, ch4-start, chapter-4-done, star-pair, ch5-offer-view, ch5-pass-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #27 Monument Valley (GAME_IP_STRATEGY.md).
Tested (Playwright chromium, 390x844 + 1280x720 + 360x600): returning player (20 friends, ch3 done) -> Chapter 4 button -> 3 scenes -> bot solved puzzles 21-25 with real canvas taps (taps 4,9,12,13,19; 1,1,2,2,3 star pairs) -> 3 end scenes -> end modal -> Chapter Pass offer -> reload keeps 25 friends; fresh player still gets intro with 10 slots; 0 console errors. Screenshots checked (stories, star tiles, win cards, 5-row house at all 3 sizes).
Data: rl still only open 1 (12-23) - too little for funnel work.
Next: chapter 5 "The letter" (new beat), short "house lights up" share clip for chapter ends; funnel work as soon as opens > 20.

## 2026-12-24 (run 7) - "House lights up" movie (Unpacking lesson: one short clip sells the game)
Built (index.html, one file, offline, no CDN):
- Share menu has a new button "Make a little movie". The house plays a 6 s light-up on screen while a hidden 720x1280 canvas records it (MediaRecorder; MP4 where the browser can, else WebM): all friends start icy and shiver, Ranta's flame dips 1 -> 0.32 and looks at them (mouth line), a spark flies to each friend in shelf order and it warms + hops, the room light comes up, the flame returns 1.35 with a grin and a ting. Captions (A1): "Ranta shares its light..." -> "...and the light comes back!", end card "My Lantern House: N friends" + "Play: ranta46.github.io/paintparade/ranta". Link source ?s=clip.
- "Your movie is ready!" -> Share my movie (Web Share with the file on phones) or save (download). No MediaRecorder -> falls back to the picture card. Not offered while Ranta is on a walk.
- Events: clip-tap, clip-made, clip-share, clip-save, clip-fail, clip-nosupport, src-clip (added to TremenVR/tools/vr_collect.py).
- Strategy case #30 Peridot (Niantic): a pet with no single face never became an IP -> keep one fixed Ranta; personalisation lives in the house and friends.
Tested (Playwright chromium, 390x844 + 1280x720 + 360x600, 25/7/15 friends): share menu -> movie plays live -> recorder made a 6.2 s MP4 (~0.92 MB) each time -> ready modal -> saved download -> back to the house, friends kept; frames of the video checked with ffmpeg (icy -> warm order, captions, end card); fresh player: title -> intro -> bot solved puzzles 1-5 (taps 1,4,6,6,6) -> chapter 1 end; 0 console errors. Fixed after screenshots: bottom title overlapped the end card during the fade.
Data: rl still only open 1 (12-23) - too little for funnel work. The leak is before 'open' (traffic): the movie is the first in-game tool made to bring new players.
Next: chapter 5 "The letter" (new beat), offer the movie at each chapter end; funnel work as soon as opens > 20.

## 2026-12-24 (run 8) - M3 step 4: Chapter 5 "The letter" (Slime Rancher lesson: one clear trait per friend)
Built (index.html, one file, offline):
- After chapter 4 the house button / end modal opens "Chapter 5: The letter" (was a coming-soon fake door): 3-panel scene (Ranta opens the letter; "Oh no! The snow made the words go away."; "Maybe light can bring the words back." - one line glows as Ranta's flame dips) -> puzzles 26-30.
- New beat: PAPER tiles - pieces of the wet letter sit on the light path (1-3 per board, mixed with snow, ice, candle, star pairs). When the light reaches a piece it glows, sparkles and chimes. Each win card shows the letter so far ("Dear Ranta, ... . . ."), one more line per friend = a reason to play the next puzzle.
- 5 new friends, one trait each: Mailbox (flag goes up), Ice Skate, Earmuffs, Paper Plane, Letter (puzzle 30 "Send your light to the Letter"); bond memories; 6 shelf rows; a little lighthouse with a beam appears in the window after chapter 5.
- Chapter 5 end: 3-panel scene (the full letter, warm; the sender is a little lighthouse by the sea, its light is out, shivering; a road of light along the shore "Let's go to the sea!" = chapter 6 hook). End modal: "Play Chapter 6 first" (Chapter Pass fake door), "I want Chapter 6 now!", and "Make a movie of my house" (movie offered at the chapter end, as planned).
- Gift links accept friends 0-29.
- Events: puzzle-26..30-start/done, ch5-start, chapter-5-done, paper-lit, ch6-offer-view, ch6-pass-tap, clip-from-end (added to TremenVR/tools/vr_collect.py).
- Strategy case #33 Slime Rancher (GAME_IP_STRATEGY.md).
Tested (Playwright chromium over http with a non-localhost host so tracking fires; 390x844 + 1280x720 + 360x600): returning player (25 friends, ch4 done) -> Chapter 5 button -> 3 scenes -> bot solved puzzles 26-30 with real canvas taps (taps 6,8,16,18,21; paper 1,2,2,3,3) -> letter box grows on each win card -> 3 end scenes -> end modal -> Chapter Pass offer -> reload keeps 30 friends + ch5; all new events sent; fresh player still gets intro -> puzzle 1; 0 console errors. Fixed after screenshots: 6th shelf row hit Ranta's flame and the title (rows re-spaced, Ranta smaller after ch5), Ranta stood in the sea (sand shore added), win card with the letter was cut off at 360x600 (card moved up).
Data: rl still only open 1 (12-23) - too little for funnel work; the leak is traffic before 'open'.
Next: chapter 6 "The little lighthouse" (sea + boats beat), get the movie/shorts to bring players; funnel work as soon as opens > 20.

## 2026-12-24 (run 9) - M3 step 5: Chapter 6 "The lighthouse" (boats beat) + strategy case #35 Dumb Ways to Die
Built (index.html, one file, offline):
- After chapter 5 the house button / end modal opens "Chapter 6: The lighthouse" (was a coming-soon fake door): 3 scenes at the sea (Ranta and Hoshi walk to the shore; the little lighthouse is cold and dark, shivering; lost boats with "?") -> puzzles 31-35 on a sea board.
- New beat: BOAT tiles - 1-3 lost boats sit on the light path (blue badge). The moment the light reaches one, its lamp comes on with a chime and a pop - progress you can see before the puzzle is solved. Win card: "N boats found the way home! (M in all)".
- 5 new friends, one trait each: Seashell (sings), Buoy (bobs, lamp on top), Bottle (note inside), Little Boat (lamp), Lighthouse (beam sweeps; puzzle 35 "Send your light to the Lighthouse"). Bond memories. House shelves go to 6 columns (35 friends in 6 rows); a lit boat appears in the window after chapter 6.
- Chapter 6 end: Ranta's flame 1 -> 0.32 as a spark flies to the lamp, the lighthouse shines (two beams), flame returns 1.35; boats sail home; "A boat brings a little gray feather... Whose is it?" = chapter 7 hook. End modal: Chapter 7 Pass fake door + "I want Chapter 7 now!" + movie.
- Gift links accept friends 0-34.
- Events: puzzle-31..35-start/done, ch6-start, chapter-6-done, boat-lit, ch7-offer-view, ch7-pass-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #35 Dumb Ways to Die: a fan CapCut template reused in 400k+ videos gave 3.5M downloads in 30 days -> keep the 6 s movie a fixed, copyable format.
Tested (Playwright chromium, host mapped so tracking fires; 390x844 + 1280x720 + 360x600): returning player (30 friends, ch5 done) -> Chapter 6 button -> 3 scenes -> bot solved puzzles 31-35 with real canvas taps (taps 8,7,13,18,18; boats 1,2,2,3,3 = 11) -> 3 end scenes -> ch7 offer -> reload keeps 35 friends + ch6; all new events sent; fresh player still gets intro -> puzzle 1; gift link g=33 ok; 0 console errors. Fixed after screenshots: boats on tiles were too small/dark (now in a blue badge that turns gold when lit).
Data: rl still only open 1 (12-23) - too little for funnel work; the leak is traffic before 'open'.
Next: chapter 7 "The gray feather" (new beat); push the movie/shorts to bring players; funnel work as soon as opens > 20.

## 2026-12-24 (run 10) - M3 step 6: Chapter 7 "The gray feather" (wind beat) + strategy case #36 Pusheen's Place
Built (index.html, one file, offline):
- After chapter 6 the house button / end modal opens "Chapter 7: The gray feather" (was a coming-soon fake door): 3 scenes on a windy snow hill (Hoshi points up the hill with the feather; strong wind, Ranta leans; a little gray bird shivers in a cold nest) -> puzzles 36-40 on a windy-hill board.
- New beat (first timing beat): WIND tiles - 1-3 path tiles spin by themselves (one quarter turn per second, dashed blue frame, spinning swirl badge). Light can not pass a spinning tile. Tap to stop it at the right moment (chime, gold frame); tap again = it spins again. Hint stops it in the right place. Wind tiles never pair with star tiles.
- 5 new friends, one trait each: Pinwheel (spins when warm), Kite (sways), Acorn, Birdhouse (lit window), Little Bird (wing flaps; puzzle 40 "Send your light to the Little Bird"). Bond memories. House shelves go to 7 columns (40 friends in 6 rows); Little Bird flies in the window after chapter 7.
- Chapter 7 end: spark from Ranta (flame 1 -> 0.32 -> 1.35) warms the bird; it flies circles in the wind; "But its family flew far away... Where are they?" (birds flying south + "?") = chapter 8 hook. End modal: Chapter 8 Pass fake door + "I want Chapter 8 now!" + movie.
- Gift links accept friends 0-39.
- Events: puzzle-36..40-start/done, ch7-start, chapter-7-done, wind-catch, ch8-offer-view, ch8-pass-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #36 Pusheen's Place (Apple Arcade 2026: silent sticker cat in a daily-puzzle + home game; their open problem = how a silent character answers the player).
Tested (Playwright chromium, host mapped so tracking fires; 390x844 + 1280x720 + 360x600): returning player (35 friends, ch6 done) -> Chapter 7 button -> 3 scenes -> bot solved puzzles 36-40 with real canvas taps, waiting for each wind tile to face the right way (taps 6,11,7,12,21) -> 3 end scenes -> ch8 offer -> reload keeps 40 friends + ch7; all new events sent; fresh player via gift link g=38 -> +5 stars -> intro -> puzzle 1; 0 console errors. Fixed after screenshots: tip text unreadable on the white hill (hill darker, board hill darkest), bird too small in the nest, stray snow blob under the nest, flying birds in the hook invisible on the dark sky.
Data: rl still only open 1 (12-23) - too little for funnel work; the leak is traffic before 'open'.
Next: a small Ranta reaction pass (Pusheen lesson: tap Ranta in puzzles/scenes -> flame flicker + look), chapter 8 "Little Bird's family"; funnel work as soon as opens > 20.

## 2026-12-24 (run 11) - Ranta answers you (Pusheen's Place lesson: a silent character must answer the player with its body)
Built (index.html, one file, offline):
- Tap Ranta in the house or in a puzzle: Ranta now answers in turn with 4 CANON-true reactions - looks at you and blinks (flame pulse), surprise (flame 1.6 + one hop + a little step back), joy (2 hops, grin), shy (steps back, leans away, then comes back with a smile and a small hop). Each has its own small sound.
- Tap Ranta 5 times fast = THE SHARE with the player: Ranta leans to the screen, its flame dips to 0.32, a spark flies to you and the screen glows warm, the flame comes back 1.35 with a grin and the 2-note ting. Text (A1): "Ranta shares its light / with you! +1 star" - the star only once a day (a small daily reason to visit Ranta).
- In puzzles Ranta's eyes follow the tile you just tapped, and its flame glows a little each time the light goes further.
- Players who never tapped Ranta see a soft pulsing ring around Ranta in the house (goes away after the first tap).
- Events: ranta-tap (first time), ranta-tap-pz (first time in a puzzle), ranta-share (once a day) - added to TremenVR/tools/vr_collect.py.
- Research: no new verified case this run (one page could not be read) -> nothing added to GAME_IP_STRATEGY.md.
Tested (Playwright chromium, abacus calls stubbed and recorded; 390x844 + 1280x720 + 360x600): fresh player -> intro -> puzzle 1 -> tile tap (Ranta looks at it) -> 4 taps on Ranta (reactions) -> 5th fast tap = share (+1 star, rxDay set) -> bot solved puzzle 1; returning player (40 friends, ch7 done) -> house ring hint -> each of the 4 reactions screenshotted -> 5 fast taps = share (+1 star), second share the same day = no star; events sent: ranta-tap, ranta-tap-pz, ranta-share; 0 console errors. Fixed after screenshots: the share text ran off the 390 px screen (now 2 lines).
Data: rl still only open 1 (12-23) - too little for funnel work; the leak is traffic before 'open'.
Next: chapter 8 "Little Bird's family" (one new beat; the house needs a 2nd room or bigger shelves for 45 friends); funnel work as soon as opens > 20.

## 2026-12-24 (run 12) - Chapter 8 "Little Bird's family" (swap beat) + strategy case #40 Sanrio Games / toy makers
Built (index.html, one file, offline):
- After chapter 7 the house button / end modal opens "Chapter 8: Little Bird's family" (was a coming-soon fake door): 3 scenes in the night sky (Little Bird looks south, sad; Ranta, Hoshi and Little Bird fly on Paper Plane - a friend from the house helps; the bird family is lost in a dark cloud) -> puzzles 41-45 on a cloudy-sky board.
- New beat (a thinking beat, after ch7's timing beat): BIRD tiles - two path tiles sit in each other's place (one straight, one corner), shown by a matching color frame, a little bird badge and a dotted flight line between them. Tap one = they fly back and swap (no turning). Hint swaps a pair. Later boards mix birds with ice, star pairs and one wind tile.
- 5 new friends, one trait each: Little Cloud (tiny snow), Umbrella (opens), Snowflake (spins, sparkles), Balloon (floats), Bird Family (two little birds + parent; puzzle 45 "Send your light to the Bird Family"). Bond memories. House shelves go to 8 columns (45 friends in 6 rows); the bird flock flies in the window after chapter 8.
- Chapter 8 end: spark from Ranta (flame 1 -> 0.32 -> 1.35) warms the family; they fly together with Little Bird; "from under the snow: ding... ding... Who is there?" (a bell half under snow + "?") = chapter 9 hook. End modal: Chapter 9 Pass fake door + "I want Chapter 9 now!" + movie.
- Gift links accept friends 0-44.
- Events: puzzle-41..45-start/done, ch8-start, chapter-8-done, swap-tap, ch9-offer-view, ch9-pass-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #40 Sanrio Games (Apr 2026) + toy makers in games: owners move from licensing to their own games for data + margin.
Tested (Playwright chromium, host mapped to ranta46.github.io and abacus calls stubbed + recorded; 390x844 + 1280x720 + 360x600): returning player (40 friends, ch7 done) -> Chapter 8 button -> 3 scenes -> bot solved puzzles 41-45 with real canvas taps (taps 5,3,5,14,16) -> 3 end scenes -> ch9 offer -> reload keeps 45 friends + ch8; all new events sent; fresh player via gift link g=43 -> +5 stars -> intro -> puzzle 1; 0 console errors. Fixed after screenshots: bird badge too small and looked like a smiley (bigger bird with beak + dotted flight line), pair colors no longer yellow (clashed with star pairs), bell in the hook scene was invisible (now half under a snow mound with a soft glow), "Paper Plane says" line removed (friends do not talk either).
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - too little for funnel work; the leak is still traffic before 'open'.
Next: chapter 9 "Who is under the snow?" (new beat) or a short "play the new chapter" clip for the shorts; funnel work as soon as opens > 20.

## 2026-12-25 (run 13) - Chapter 9 "Under the snow" (bell beat) + strategy case #43 Unpacking
Built (index.html, one file, offline):
- After chapter 8 the house button / end modal opens "Chapter 9: Under the snow" (was a coming-soon fake door): 3 scenes on a night snow hill (ding... a bell under a snow mound; Snow Boot - a friend from the house - kicks the snow away; the bell is on a cold, stuck little sled) -> puzzles 46-50 on a snow-hill board.
- New beat (a row beat, after ch8's swap beat): BELL tiles - a gold bell sits on an empty tile; the path tiles in its row are FROZEN (frost, dashed frame, mini-bell badge) and can not be tapped ("Ring the bell!" pops up). Tap the bell = it rings and every frozen tile in that row turns once together. Later boards have 2 bells (gold row / blue row) and mix in ice, star pairs and one bird swap. Hint rings the bell the right number of times.
- 5 new friends, one trait each: Shovel (scoops), Snowball (rolls), Little Tree (twinkling lights), Snowman (waves its stick arm, red scarf), Little Sled (its bell swings; puzzle 50 "Send your light to the Little Sled"). Bond memories. House shelves go to 9 columns (50 friends in 6 rows); the Little Sled slides across the window after chapter 9.
- Chapter 9 end: spark from Ranta (flame 1 -> 0.32 -> 1.35) warms the sled; Ranta rides it down the hill with Hoshi; "From the hill, Ranta sees a far town. It is all dark... Why?" (dark town + "?", ties back to ch1 "Who took the town's lights?") = chapter 10 hook. End modal: Chapter 10 Pass fake door + "I want Chapter 10 now!" + movie.
- Gift links accept friends 0-49. Puzzle counter shows "/ 50" in chapter 9.
- Events: puzzle-46..50-start/done, ch9-start, chapter-9-done, bell-ring, frost-tap, ch10-offer-view, ch10-pass-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #43 Unpacking (a never-seen character told only through her things: "No item? No trait!").
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720 + 360x600): returning player (45 friends, ch8 done) -> Chapter 9 button -> 3 scenes -> frozen-tile tap shows "Ring the bell!" -> bot solved puzzles 46-50 with real canvas taps (bells, ice, star pair, bird swap; hint on 48) -> 3 end scenes -> ch10 offer -> reload keeps 50 friends + ch9; all new events sent; fresh player via gift link g=48 -> +5 stars -> intro -> puzzle 1 solved; 0 console errors. Fixed after screenshots: counter said "46 / 45", "Tap to go on" unreadable on the white hill (hill darker), buried bell + "ding..." too small, the ride scene showed the sled off-screen.
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; too little for funnel work; the leak is still traffic before 'open'.
Next: Unpacking lesson - each friend leaves one small thing in the Lantern House that hints at the story (tap = its own sound); chapter 10 "The dark town"; funnel work as soon as opens > 20.

## 2026-12-25 (run 14) - Chapter 10 "The far town" (lamp beat) + strategy case #44 cozy life-sims (Tencent / miHoYo)
Built (index.html, one file, offline):
- After chapter 9 the house button / end modal opens "Chapter 10: The far town" (was a coming-soon fake door): 3 scenes (Ranta + Hoshi ride the Little Sled to the dark far town; all windows are shut; one old cold street lamp) -> puzzles 51-55 on a dark-town board.
- New beat (an order beat, after ch9's row beat): LAMP + SHUT tiles - a path tile has a little street lamp (gold / blue frame); path tiles after it are covered by wooden shutters with a lamp badge and can not be tapped ("Light the lamp first!"). When the light reaches the lamp it glows, chimes and its shutters slide open (they stay open). Later boards have 2 lamps and mix in snow, ice, candle, one star pair and one bell. Hint opens a shut tile too.
- 5 new friends, one trait each: Window (shutters flap open), Hot Water Bottle (squishes, steam), Gingerbread House (chimney puffs, gumdrops), Toy Train (wheels turn, chugs, smoke), Street Lamp (glows with a light cone; puzzle 55 "Send your light to the Street Lamp"). Bond memories. House shelves go to 10 columns (55 friends in 6 rows); the Street Lamp glows in the house window after chapter 10.
- Chapter 10 end: spark from Ranta (flame 1 -> 0.32 -> 1.35) warms the Street Lamp; the town's windows light up one by one with the new friends; "But on a roof, something big is asleep... Who is it?" (a dark sleeping shape + zzz + "?") = chapter 11 hook. End modal: Chapter 11 Pass fake door + "I want Chapter 11 now!" + movie.
- Gift links accept friends 0-54. Counter "/ 55" in chapter 10.
- Events: puzzle-51..55-start/done, ch10-start, chapter-10-done, shut-tap, lamp-lit, ch11-offer-view, ch11-pass-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #44: Tencent Animula Nook / miHoYo Petit Planet - China's gacha giants pivot to cozy "small things + a home" life-sims (Naavik 2026-05-03).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720 + 360x600): returning player (50 friends, ch9 done) -> Chapter 10 button -> 3 scenes -> shut-tile tap shows "Light the lamp first!" -> bot solved puzzles 51-55 with real canvas taps (6-17 taps each; lamps opened shutters, ice, star pair, bell) -> 3 end scenes -> ch11 offer -> reload keeps 55 friends + ch10; all new events sent; 0 console errors. Fixed after screenshots: "Tap to go on" unreadable on white snow (ground now blue-gray), sleeper on the roof floated above the tower.
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; too little for funnel work; the leak is still traffic before 'open'.
Next: Unpacking lesson - each friend leaves one small thing in the Lantern House that hints at the story (tap = its own sound); or a "play chapter 10" short for the shorts; chapter 11 "Who is asleep?"; funnel work as soon as opens > 20.

## 2026-12-25 (run 15) - Weekly vote "Who should Ranta help next?" (Sumikko Gurashi lesson) + strategy case #48
Built (index.html, one file, offline):
- New house button "Vote" (right side, shows after 3 friends, once per week): a card "Who should Ranta help next? These friends are cold. Pick one!" with 3 new cold objects drawn in SVG (shiver lines, worried face). Tap one = +1 star (once a week) + "Thank you! Ranta will look for the <name>." The button hides until next week (Monday-based week from 12-21).
- 4-week pool of 12 objects (no repeats of the 55 friends): Donut/Ice Cream/Candle, Kettle/Little Pie/Toast, Rubber Duck/Pudding/Popsicle, Lunch Box/Egg/Noodle Bowl.
- The end-of-content modal (all 55 friends, ch11 coming soon) also has "Who should Ranta help next?" - the most loyal players can tell us what they want; after voting it shows their pick.
- Why: Sumikko Gurashi / Rilakkuma puzzle games keep an 8-year IP alive with fan VOTES for the next characters + dated events; for us the votes also feed the shorts (RUNBOOK G4: top-voted object = next short's partner, "You voted, Ranta came!").
- Events: vote-open, vote-<id> (12 ids), vote-from-end (added to TremenVR/tools/vr_collect.py).
- Strategy case #48 Sumikko Gurashi / Rilakkuma puzzle games (Imagineer).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720 + 360x600): returning player (10 friends) -> Vote button -> 3 cards -> vote Ice Cream -> +1 star, saved, button hidden, still hidden after reload; 55-friend player -> More -> end modal -> vote Donut -> re-open shows the saved pick (no second star); fresh player shows no Vote button; events sent: vote-open, vote-icecream, vote-from-end, vote-donut; 0 console errors. Fixed after screenshots: a tinted square behind each drawing, donut hole sat on the face, pie lattice crossed the pie's face.
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; too little for funnel work; the leak is still traffic before 'open'.
Next: when votes come in, make the winner the next short + a ch11 friend; Unpacking lesson (friends leave small things in the house); chapter 11 "Who is asleep?"; funnel work as soon as opens > 20.

## 2026-12-25 (run 16) - "Ranta's box": 10 keepsakes, one per finished chapter (Unpacking + GDC 2025 "Making Collectibles Count") + strategy case #50
Built (index.html, one file, offline):
- New house button (box icon, top bar, after chapter 1) with a red NEW badge when a keepsake is unseen. Opens "Ranta's box": 10 slots; each finished chapter (ch1-ch10) leaves one thing a friend gave Ranta (Little spoon, Ice marble, Tower key, Star dust, Stamp, Sea shell, Gray feather, Nest twig, Sled bell, Lamp glass); locked slots show "?" + "Ch N".
- Tap a keepsake = it pops in big, plays its own 3-note sound, shows one A1-A2 line, +1 star the first time. The lines are small ambiguous clues that all point at the chapter 11 sleeper ("a big, soft, gray hair", "Wake me at the last light", "a slow, big breath", "too big for a little bird", "the lights went up... to the roof") = fans can guess who it is before ch11.
- Existing players get their keepsakes at once (from saved chapter flags).
- Events: box-open, keep-1..10-look (added to TremenVR/tools/vr_collect.py).
- Strategy case #50 Joe Morrissey GDC 2025 "Making Collectibles Count" + Spiritfarer items.
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720 + 360x600): 25-friend player (ch1-4) and 55-friend player (ch1-10) -> box -> 4 / 10 and 10 / 10 -> tap Tower key -> +1 star, second look no star, NEW badge clears, saved; fresh player shows no box button; events box-open, keep-3-look sent; 0 console errors. Fixed after screenshots: top bar wrapped "Friends 55 / 55" and made tall buttons at 360 px (box is icon-only now, pills nowrap).
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; too little for funnel work; the leak is still traffic before 'open'.
Next: chapter 11 "Who is asleep?" (pay off the keepsake clues; vote winner as a ch11 friend); a short that shows a keepsake + "Who is it?" to bring players in; funnel work as soon as opens > 20.

## 2026-12-25 (run 17) - Chapter 11 "The big sleeper" (fur / breath beat) + strategy case #53 Cats & Soup
Built (index.html, one file, offline):
- After chapter 10 the house button / end modal opens "Chapter 11: The big sleeper" (was a coming-soon fake door): 3 scenes on a moonlit roof (Ranta + Hoshi go up to the roof; something big is asleep on a big gray bag of lights - pays off ch1 "A big gray bag. It is full of little lights!"; its breath is cold and Ranta is a little scared = canon "a bit timid") -> puzzles 56-60 on a roof board.
- New beat (a breath/order beat, after ch10's lamp order beat): FUR tiles - soft tiles with a fluffy frame and a "z" badge. Every 4.5 s the sleeper breathes (soft low sound, a pale wave goes down the board, "zzz" at the board corner, fur tiles shake 1 s before); every fur tile that is NOT lit turns one step. Lit fur tiles go warm/gold and stay still -> build the path from the light. Hinted fur tiles stay calm. Later boards mix fur with snow, ice, candle, one star pair, one lamp + shutters.
- 5 new friends, one trait each: Chimney (smoke rings), Night Cap (pom-pom swings), Pillow (squish, a feather floats), Wool Ball (rolls, thread wiggles), Big Gray Cat (tail swish, whiskers; puzzle 60 "Send your light to the big sleeper"). Bond memories. House stays 10 columns (60 friends = 6 full rows); Big Gray Cat sleeps in the house window after chapter 11.
- Chapter 11 end: "But Ranta is brave" - spark from Ranta (flame 1 -> 0.32 -> 1.35) warms the sleeper; "It is a big gray cat! It was cold, so it took the lights." (eyes open, the lights fly out of the bag back to the sky); "But one tiny blue light stays... Whose is it?" = chapter 12 hook. End modal: Chapter 12 Pass fake door + "I want Chapter 12 now!" + vote + movie.
- Gift links accept friends 0-59. Counter "/ 60" in chapter 11.
- Events: puzzle-56..60-start/done, ch11-start, chapter-11-done, fur-breath, fur-keep, ch12-offer-view, ch12-pass-tap (added to TremenVR/tools/vr_collect.py).
- Strategy case #53 Cats & Soup (40M -> 60M -> 80M+ downloads; milestone gift events; activity books = a friend "encyclopedia" product).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720 + 360x600): 55-friend player (ch10 done) -> Chapter 11 button -> 3 scenes -> puzzle 56 waited for a breath (fur-breath sent) -> bot solved puzzles 56-60 with real canvas taps (4-19 taps; hint on 58, ice, star pair, lamp) -> 3 end scenes -> ch12 offer -> house 60/60 -> reload keeps 60 friends + ch11; all new events sent; 0 console errors. Fixed after screenshots: caption ran over the moon (moon lower in scenes), the cat and its bag were cut off at the right edge.
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; too little for funnel work; the leak is still traffic before 'open'.
Next: a "Ranta and the big gray cat" short (cat = cold object partner rule: big soft cat on a bag of lights) that ends with the play link; keepsake 11 (a gray whisker); chapter 12 "Whose blue light?"; funnel work as soon as opens > 20.

## 2026-12-25 (run 18) - Link preview card + home-screen icon (fix traffic before 'open') + strategy case #56 Neko Atsume 2
Built (paintparade/ranta, still offline, no CDNs):
- og.jpg (1200x630, 69 KB): Ranta warm in the snow with Mug, Mitten, Cookie, Teacup + "Ranta's Lantern House / Share your light. Warm cold little friends. / Free - Play now". Drawn with the game's own drawRanta/drawFriend (canon look). Meta: og:image/url/type/size/alt + twitter summary_large_image. Before this, every link in captions/bios/LINE showed no picture.
- Icons from the same drawing: favicon.png (64), apple-touch-icon.png (180), icon-512.png; manifest.webmanifest (start_url ./?s=home, portrait, standalone) = "Add to Home Screen" shows Ranta.
- Events: home-install (first launch from the home-screen icon), home-open (every launch from it), src-home (added to TremenVR/tools/vr_collect.py).
- First story screen: "Tap to go on" was nearly invisible on the white snow (the first screen after first-tap = funnel step) -> now a dark pill with an arrow.
- Strategy case #56 Neko Atsume 2 (same loop + social visit after 10 years).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): ?s=home -> open, src-home, home-install (once), home-open (every load); manifest/og.jpg/favicon served 200 and parse; fresh player taps title -> story scenes -> reaches puzzle 1; 0 console errors. Looked at og.jpg + icons: first icon cut the flame (scaled down), "Free - Play now" was white on snow (now ink).
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; the leak is still traffic before 'open'.
Next: "Visit my Lantern House" link (Neko Atsume 2 lesson: see a friend's house + leave a gift); check link previews on Threads/Bluesky once deployed; keepsake 11 + chapter 12 "Whose blue light?"; funnel work as soon as opens > 20.

## 2026-12-25 (run 19) - "Visit my Lantern House" link (the house is the ad; shared light comes back) + strategy case #59 Animal Crossing: Pocket Camp
Built (index.html, one file, offline):
- Share menu: new "Invite a friend to my house" -> share/copy link ?s=visit&v=<friends>&d=<deco bits>&h=<random 6-char house id> (no names, no account).
- Visit screen: the friend's house drawn with the game's own house renderer from the link (friends, chapters, window, deco), read-only; pill "A friend's house" + "Friends N"; tap friends to hop, tap Ranta to bounce. One action: "Leave a little light" -> Ranta's flame goes to a friend and comes back (canon), +1 star for the visitor, once per house. Then "Make my own house" (new player -> chapter 1 intro) / "Go to my house" (old player; own save never touched).
- Host side: on the next open the game reads abacus rl.v1.lights-<id>; new lights -> "Friends came to visit! N friends left a little light" +N stars (max 10 at once). Own link / bad params -> normal house.
- Events: visit-open, visit-light, visit-play, visit-home, visit-send-tap/done/copy, visit-back, src-visit (added to TremenVR/tools/vr_collect.py).
- Strategy case #59 Animal Crossing: Pocket Camp (one-tap kudos visits).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 25-friend owner -> Share -> Invite (link captured) -> fresh visitor opens it -> visit scene -> taps friend + Ranta -> Leave a light (+1 star, saved, button gone after reload) -> Make my own house -> intro story; 55-friend player visits a 60 house -> Go to my house keeps 55 friends + own deco; 3-friend house; owner with lights 3 -> modal +3 stars, visGot saved; own link and bad params -> house; all events sent; 0 console errors. Fixed after screenshots: the "Say hi" line sat on Ranta's flame (moved above the buttons).
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; the leak is still traffic before 'open'.
Next: shorts end card "Visit Ranta's house" with a ?s=visit link of a full 60-friend house (best landing page); keepsake 11 + chapter 12 "Whose blue light?"; funnel work as soon as opens > 20.

## 2026-12-25 (run 20) - Chapter 12 "The blue light" (FOG beat) + keepsakes 11-12 + strategy case #62 Tamagotchi on phones
Built (index.html, one file, offline):
- After chapter 11 the house button / end modal opens "Chapter 12: The blue light" (was a coming-soon fake door): 3 scenes on a foggy snow hill (the tiny blue light from the ch11 hook is cold; its home is a star in the sky; a cold fog hides the way) -> puzzles 61-65.
- New beat FOG tiles: a fog tile blocks light and can not be tapped ("Light a tile next to it!") until a tile next to it is lit; then the fog blows away (puff + 2-note chime) = the path opens step by step from Ranta. Later boards mix fog with snow, ice, candle, a star pair, and fur (2) on the last board. Always solvable (fog never on the first two path tiles; each fog tile's path neighbour lights first).
- 5 new friends, one trait each, 4 from the vote pool: Kettle (steam puffs), Candle (flame flickers), Donut (sprinkles twinkle), Rubber Duck (bobs), Little Blue Star (twinkles, blue glow; puzzle 65 "Send your light to the little blue star"). Bond memories. House row 7 (65 friends, rows tightened); Little Blue Star twinkles in the house window after chapter 12.
- Chapter 12 end: Ranta shares its light (flame 1 -> 0.32 -> 1.35), the fog goes away, the blue star flies home to its gap in the sky and a blue spark comes back to Ranta; hook: big footprints in the snow. End modal: Chapter 13 Pass fake door + "I want Chapter 13 now!" + vote + movie.
- Ranta's box: keepsake 11 Gray whisker (sorry + thank you from the cat), keepsake 12 Big button (from "a very, very big coat" = ch13 clue). Box 12/12.
- Vote pool: Donut, Candle, Kettle, Rubber Duck moved into the game -> replaced by Cupcake, Thermos, Jelly, Rice Ball (same weeks).
- Gift links accept friends 0-64, visit links up to 65.
- Events: puzzle-61..65-start/done, ch12-start, chapter-12-done, fog-tap, fog-clear, ch13-offer-view, ch13-pass-tap, keep-11/12-look, vote-cupcake/thermos/jelly/riceball (added to TremenVR/tools/vr_collect.py).
- Strategy case #62 Tamagotchi on phones (big toy IP stayed modest; needs meters + paid skip-waits + $99 IAPs).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 60-friend player (ch11 done) -> Chapter 12 button -> 3 scenes -> tapped a fog tile (blocked, message, fog-tap sent) -> bot solved puzzles 61-65 in path order with real canvas taps (8-18 taps each, fog cleared by light) -> 3 end scenes -> ch13 offer -> house 65/65 -> box 12/12 -> keepsake 12 (+1 star) -> reload keeps 65 friends + ch12; all new events sent; 0 console errors. Fixed after screenshots: footprints looked like fish (now big pads + 3 toes), blue star too small in scenes.
Data: rl open 2, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; the leak is still traffic before 'open'.
Next: shorts with Kettle/Candle/Donut/Duck partners ending on the play link (traffic is the leak); chapter 13 "The big footprints"; funnel work as soon as opens > 20.

## 2026-12-25 (run 21) - Title plays the core beat (fix the "Flats" before first play) + strategy case #65 Apple Onboarding for Games
Built (index.html, one file, offline):
- New players' title is now interactive: Ranta (dim flame, pulsing ring) + a cold shivering Mug, pill "Mug is cold! Tap Ranta". One tap anywhere: Ranta goes "o", the light flies in an arc to Mug (flame 0.75 -> 0.32), Mug warms red, steams and hops, the light comes back bigger (flame 1.35, 3-note chime) = canon "shared light comes back" in 2 s; pill "Thank you! The light came back." Auto-continues after 3.4 s (tap to skip after 0.6 s).
- Intro shortened for first play: new story "intro2" = 2 scenes ("One night, all the town's lights went out." / "Now everything is cold. But Ranta can help!") instead of 4, then puzzle 1. Gift/visit "make my own house" paths use it too; the old 4-scene intro stays for the Story button replay. Returning players and gift-link arrivals keep their title/house as before.
- Events: title-v2 (new-player title shown), title-share (the first tap) (added to TremenVR/tools/vr_collect.py).
- Strategy case #65 Apple "Onboarding for Games" (start play at launch, teach by doing, short skippable intros).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): fresh player -> title-v2 -> tap -> light to Mug and back (screenshots at 0.5 s and 1.8 s) -> 2 scenes -> puzzle 1 (S.intro=1, puzzle-1-start sent) -> reload goes to the house; events open, day, title-v2, first-tap, title-share, puzzle-1-start; 0 console errors. Fixed after screenshots: Mug too small next to Ranta (64 -> 82).
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; the leak is still traffic before 'open', then title -> first tap.
Next: shorts with Kettle/Candle/Donut/Duck partners ending on the play link (traffic is the leak); chapter 13 "The big footprints"; compare title-share/title-v2 once opens > 20.

## 2026-12-25 (run 22) - Hug Ranta + "A soft Ranta to hug?" plush fake door (price test) + strategy case #68 Disney Tsum Tsum
Built (index.html, one file, offline):
- Customer value (Connection): the hidden long-press hug is now taught - after 3 friends the house shows a "Hold Ranta for a hug" pill under Ranta until the first hug; a full hug plays a soft 2-note chime. Events hug-first (once), hug (once a day).
- Plush demand (Tsum Tsum lesson: the game sold the plush): after the first hug, one honest coming-soon card "A soft Ranta to hug?" with a snapshot of Ranta from the house, "About 15 cm. Very soft and warm.", ONE random price per device ($15 / $24 / $35, saved), "Nothing to pay now". "I want one!" -> "Who should be the next soft toy?" (Mug, Cookie, Mitten, Teacup, Hoshi, Only Ranta). Shown automatically only once; also the first line of the paid Shop ("Soft Ranta toy").
- Events: hug, hug-first, plush-view, plush-view-hug/shop, plush-price-<15|24|35>-view, plush-want, plush-want-<price>, plush-no, buy-intent-plush, plush-next-<id> (added to TremenVR/tools/vr_collect.py).
- Strategy case #68 LINE: Disney Tsum Tsum (1.6M plush in Japan via in-app promotion; $1B game revenue by 2017; we skip its paid random boxes).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): fresh player -> title tap -> story -> puzzle 1 solved by bot (puzzle-1-done); 5-friend player -> hug pill shown -> long-press 1.3 s -> hug -> plush card (price per device) -> I want one -> Mug -> Shop shows the toy as wanted -> reload: pill gone, a second hug does not reopen the card; all new events sent; 0 console errors. Fixed after screenshots: the card hid Ranta (card moved up + Ranta snapshot inside the card).
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-24) - unchanged; the leak is still traffic before 'open'.
Next: chapter 13 "The big footprints"; read plush-want by price once plush-view > 20 (then a Makeship-style petition, case #67); funnel work as soon as opens > 20.

## 2026-12-25 (run 23) - Chapter 13 "The big footprints" (BIG BUTTON beat) + keepsake 13 + strategy case #71 Love and Deepspace
Built (index.html, one file, offline):
- After chapter 12 the house button / end modal opens "Chapter 13: The big footprints" (was a coming-soon fake door): 3 scenes (Ranta and Hoshi follow the big paw prints; a big bear shakes in the snow; its big coat has no button, the wind comes in) -> puzzles 66-70.
- New beat BIG BUTTON tiles: a big red/blue coat button sits on an empty tile; path tiles next to it are "sewn" (dashed stitch border + small button mark) and can not be tapped ("Press the big button!"); pressing the button turns every sewn tile next to it once (press squash + 2-note thump). Always solvable (all sewn tiles of one button need the same number of presses). Later boards mix buttons with snow, ice, a star pair, candle and fog.
- 5 new friends, one trait each, 4 from the vote pool: Cupcake (cherry bounces), Thermos (steam puffs), Jelly (wiggles), Rice Ball (sparkles), Big Bear (big coat: 2 buttons and flapping when cold, 3 buttons when warm). Bond memories. House 70 friends (row 7 full); Big Bear peeks into the house window after chapter 13.
- Chapter 13 end: Ranta shares its light (flame 1 -> 0.32 -> 1.35), the bear warms; Ranta gives back the big red button (keepsake 12 pays off), hearts; hook: a big ship stuck in the ice. End modal: Chapter 14 Pass fake door + "I want Chapter 14 now!" + vote + movie.
- Ranta's box: keepsake 13 Little anchor (clue for ch14). Box 13/13.
- Vote pool: Cupcake, Thermos, Jelly, Rice Ball moved into the game -> replaced by Pancake, Muffin, Snow Boot, Soup Pot (same weeks).
- Gift links accept friends 0-69, visit links up to 70.
- Events: puzzle-66..70-start/done, ch13-start, chapter-13-done, button-press, sew-tap, ch14-offer-view, ch14-pass-tap, keep-13-look, vote-pancake/muffin/boot/soup (added to TremenVR/tools/vr_collect.py). RUNBOOK G6: ch13 friends are canon shorts partners.
- Strategy case #71 Love and Deepspace (story retains, character events earn; a surprise cast change cut spend 68%).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 65-friend player (ch12 done) -> Chapter 13 button -> 3 scenes -> tapped a sewn tile (blocked, message, sew-tap sent) -> bot solved puzzles 66-70 with real canvas taps (3-10 taps each, buttons pressed, ice melted, fog cleared by light) -> 3 end scenes -> ch14 offer -> house 70/70 -> box -> keepsake 13 (+1 star) -> reload keeps 70 friends + ch13; fresh player title -> story -> puzzle 1 still works; all 4 vote weeks render; all new events sent; 0 console errors.
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-24, no newer file) - unchanged; the leak is still traffic before 'open'.
Next: a "Keep my house" save link (case #69: in-app browsers lose saves; Plink/Gloamrun have it, Ranta not yet); a Ranta character event (case #71); funnel work as soon as opens > 20.

## 2026-12-25 (run 24) - "Keep my house" save link (in-app browsers lose saves) + strategy case #73 Pokémon Sleep
Built (index.html, one file, offline):
- Customer value (Staying / trust, case #69): Share menu -> "Keep my house (save link)" opens a card with a Ranta snapshot, Friends / Chapters / stars, the link (https://ranta46.github.io/paintparade/ranta/#save-<base64 save>) and "Save my link" (share sheet, else copy, else select). Nothing leaves the device except through the player's own share.
- Opening a save link: "Your house is here!" with the save's numbers; if this browser already has a house it warns it will be replaced. "Bring my house" loads it (same house id, so visit lights keep coming) -> "Ranta came with you!"; "Start new"/"Keep this one" leaves the own save untouched. Broken link -> friendly message, house. Hash is cleared after use.
- One-time nudge: in Instagram/TikTok/FB/LINE in-app browsers, after chapter 1, the card opens once on the house ("This app can forget your game.").
- Events: save-open, save-nudge, save-copy, save-shared, save-copied, save-load-open, save-load, save-new, save-bad (added to TremenVR/tools/vr_collect.py).
- Strategy case #73 Pokémon Sleep (rare-friend limited events make the money; dead months after events).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 25-friend owner -> Share -> Keep my house -> link captured (584 chars) -> Save my link (copy fallback message) -> fresh browser opens link -> Bring my house -> 25 friends, 41 stars, same hid, hash cleared, survives reload; 3-friend browser opens link -> replace warning -> Keep this one keeps 3; broken link -> message -> house; Instagram UA + ch1 -> nudge once, not again after reload; fresh player title -> tap -> story still works; all events sent; 0 console errors. Fixed after screenshots: "Ranta came with you!" card hid the friends (moved to the top).
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-24, no newer file) - unchanged; the leak is still traffic before 'open'.
Next: a dated Ranta "rare friend comes to town" winter event (case #71/#73: events earn) with a "meet sooner" fake door; chapter 14 "The ship in the ice"; funnel work as soon as opens > 20.

## 2026-12-25 (run 25) - Winter visitor event "Ice Lantern" (dated rare friend + "meet sooner" fake door) + strategy case #76 Pocket Camp Complete
Built (index.html, one file, offline):
- First dated character event (case #71/#73: character events earn, story retains): from 2026-12-25 to 2027-01-07 a rare winter visitor, Ice Lantern (a little lantern made of ice from the far north; new drawing 'icelamp', blue-white flame when warm), waits cold beside Ranta in the house (needs 1+ friend).
- One light puzzle per calendar day for 3 days (4x5, harder each day, day 2-3 add snow); each day it is cold again ("The night wind blew"). Day 3: "Ice Lantern moves in!" +5 stars; it stays in the house forever, glowing. +2 stars per day. Progress dots 1-2-3 + "Only N days left (to Jan 7)".
- House: "Visitor!" knock button (left column) when today's puzzle is ready, "n / 3" button otherwise; the event card opens automatically once.
- Honest fake door after day 1 / when waiting: "Meet Ice Lantern now? Open all 3 days today. $0.99. Coming soon. Nothing to pay now." (deterministic, never a random box).
- Events: ev1-view, ev1-view-auto/house, ev1-start, ev1-start-1..3, ev1-done-1..3, ev1-home, ev1-sooner-view/want/no, buy-intent-evsooner, offer-view/tap-evsooner (added to TremenVR/tools/vr_collect.py).
- Strategy case #76 Animal Crossing: Pocket Camp Complete (paid one-time edition after F2P end; save carry-over).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 5-friend player -> auto card -> day 1 puzzle solved by bot with real canvas taps -> win card -> Can't wait? -> I want this -> house (1/3) -> day changed (2 reloads) -> days 2 and 3 solved -> move-in card -> house shows warm Ice Lantern -> reload keeps n=3, button gone; fresh player title -> story unaffected (no event button); Gift + Visitor + Knock buttons do not overlap; all ev1 events sent; 0 console errors. Fixed after screenshots: progress dots invisible on the cream card; Ice Lantern too small / touched the Help button at 1280x720.
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-24, no newer file) - unchanged; the leak is still traffic before 'open'.
Next: shorts with Ice Lantern as a winter partner ending on the play link (event ends Jan 7); chapter 14 "The ice ship"; read ev1-sooner-want / ev1-sooner-view when views > 20.

## 2026-12-25 (run 26) - Chapter 14 "The ice ship" (DRIFT beat: turn the ship's wheel, the ice row slides) + keepsake 14 + strategy case #77 Rilakkuma Relaxation Puzzle
Built (index.html, one file, offline):
- After chapter 13 the house button / end modal opens "Chapter 14: The ice ship" (was a coming-soon fake door): 3 scenes (Ranta, Hoshi and Big Bear walk on the frozen sea; the big ship is cold and dark; the ice holds it and moves, crack!) -> puzzles 71-75 on a frozen-sea board.
- New beat DRIFT ice rows: a ship's wheel sits on an empty tile; its row is ice (blue tiles, moving dashed band); tapping the wheel slides every other tile of the row one step right (the last comes back on the left; slide animation + wheel spin + 2-note sound). Rows start shifted 1-4 steps with at least one tile that can not fit, so the row really must be moved; wheel back to start = solvable. Hint turns the wheel home first. Later boards mix 2 wheels with star pairs, fog, snow, ice and a candle.
- 5 new friends, one trait each, all from the fan vote: Pancake (syrup drips, butter melts), Muffin (top puffs), Soup Pot (lid hops, steam), Ice Cream (sprinkles dance), Big Ship (portholes light, smoke, flag waves, rocks). Bond memories. House 75 friends (8 rows); Big Ship sails across the house window after chapter 14.
- Chapter 14 end: Ranta shares its light (flame 1 -> 0.32 -> 1.35), the ship warms, the ice opens, "Toot, toot!"; hook: a little compass that points north. End modal: Chapter 15 Pass fake door + "I want Chapter 15 now!" + vote + movie.
- Ranta's box: keepsake 14 Little compass (clue for ch15 + the Ice Lantern 'from the far north'). Box 14/14.
- Vote pool: Pancake, Ice Cream, Muffin, Soup Pot moved into the game -> replaced by Waffle, Marshmallow, Lollipop, Pretzel (same weeks); old votes still show their thank-you card.
- Gift links accept friends 0-74, visit links up to 75.
- Events: puzzle-71..75-start/done, ch14-start, chapter-14-done, wheel-turn, ch15-offer-view, ch15-pass-tap, keep-14-look, vote-waffle/marsh/lolly/pretzel (added to TremenVR/tools/vr_collect.py). RUNBOOK G7: ch14 friends are canon shorts partners.
- Strategy case #77 Rilakkuma Relaxation Puzzle (licensor game = 3-match + dress + room; 30,000 pre-reg milestone unlocks a sofa for all) + Moloco seminar (revenue pattern shows only from month 3).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 70-friend player (ch13 done) -> Chapter 14 button -> 3 scenes -> bot solved puzzles 71-75 with real canvas taps (wheel turns + tile taps, 4-23 taps each) -> 3 end scenes -> ch15 offer -> house 75/75 -> box -> keepsake 14 (+1 star) -> reload keeps 75 + ch14; hint on puzzle 71 turns the wheel home; level generator gives a wheel on all 5 boards; new vote week renders; fresh player title -> story -> puzzle 1 still works; all new events sent; 0 console errors. Fixed after screenshots: cold ship invisible on pale ice and ice slabs hid its face (horizon lowered, slabs flatter); puzzle tip text on pale ice (ice moved below it); ship drove off-screen when sailing.
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-24, no newer file) - unchanged; the leak is still traffic before 'open'.
Next: community goal counter (case #77: "when N players warm the Big Ship, everyone gets a ship lamp") = a reason to share; shorts with Big Ship / Ice Lantern ending on the play link; chapter 15 "The far north".

## 2026-12-25 (run 27) - "Wish Star" community goal (everyone lights one star together) + strategy case #80 community milestones
Built (index.html, one file, offline):
- Customer value (belonging + a daily reason to come back + a reason to invite): after 3 friends a "Wish Star n / goal" chip sits right of the house window. Each player can give ONE light a day ("Give my light", +1 star, Ranta's share-light animation). The light goes to a shared town total (abacus key rl.v1.wish-light, hit returns the total; the house reads it once per session).
- Milestones for EVERYONE (claimed when a player sees the total): 10 lights +3 stars; 25 the Wish Star shines in the house window (a small star in the window grows from gray to gold with the total); 50 a secret line "Far in the north there is a house of ice. A little lantern lives there." (+5, ch15 / Ice Lantern clue); 100 warm snow lights fall in every house (+10). Goals are small on purpose (traffic is tiny); raise them when opens grow.
- "Everyone did it!" card when a milestone is reached; "Ask a friend to help" share link ?s=wish (opens the card for players with a house; new players count as src-wish). One auto card the first time.
- Events: wish-view(-auto/house/link), wish-give, wish-give-first, wish-give-3, wish-m1..m4, wish-ask(-done/-copy), src-wish (added to TremenVR/tools/vr_collect.py; wish-light = the town total).
- Strategy case #80 SWGOH / Disney Speedstorm / Triple Match 3D community milestones.
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed with a counter; 390x844 + 1280x720): 5-friend player with town total 9 -> auto card 9/10 -> Give my light -> total 10 -> "Everyone did it! +3" -> chip 10/25 -> reopen card shows checkmark + "Come back tomorrow" -> reload: no repeat card, save {tot 10, me 1, got 1}; total 30 player gives -> "Your light went up!" -> Ask a friend; got-4 player via ?s=wish: gold star in window + snow lights; 75-friend house with all deco: chip does not hide tree/lights/jar; fresh player: no chip, title -> story -> puzzle 1 solved by bot (puzzle-1-done); all wish events sent; 0 console errors.
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-24, no newer file) - unchanged; the leak is still traffic before 'open'.
Next: chapter 15 "The far north" (Ice Lantern's home, compass pays off); shorts with Big Ship / Ice Lantern ending on the play link; funnel work as soon as opens > 20.

## 2026-12-26 (run 28) - Chapter 15 "The far north" (COLD beat: light gets weak, ice lamps make it strong again) + Day Pass $0.49 fake door + strategy case #85 Sumikkogurashi Farm
Built (index.html, one file, offline):
- After chapter 14 the house button / end modal opens "Chapter 15: The far north" (was a fake door): 3 scenes (the big ship sails north with the compass; a little house of ice, all lights out; "the cold makes light weak, but look: little ice lamps!") -> puzzles 76-80 on a northern-lights + frozen-sea board.
- New beat COLD: the light goes only 4 tiles from Ranta; an ice lamp on the path (placed every 3 path tiles) makes it strong again. Light colour fades gold -> pale blue as it weakens; a frost mark shows where it stopped; each ice lamp lights with a 2-note chime. Later boards mix snow, ice, star pairs, a candle and a ship's wheel.
- 5 new friends, one trait each: Waffle (squares light up one by one), Marshmallow (squish-bounce), Lollipop (swirl spins), Pretzel (twisty dance, salt twinkles), Ice House (blue-white windows, icicles, sparkles). Bond memories. House 80 friends; northern lights in the house window after chapter 15.
- Chapter 15 end: Ranta shares its light (flame 1 -> 0.32 -> 1.35), the Ice House glows, Ice Lantern comes out ("Hello!" - it lives here); hook: an old map with one very, very big light. End modal: Chapter 16 Pass fake door + "I want Chapter 16 now!" + vote + movie.
- Keepsake 15 Old map (box 15/15). Vote pool: Waffle, Marshmallow, Lollipop, Pretzel moved into the game -> Croissant, Gingerbread Man, Dumpling, Honey Pot.
- Shop: "Day Pass $0.49" fake door first in the offer ladder (case #85: tiny first price) - records offer-view/tap/buy-intent-daypass + price-0-tap.
- Gift links accept friends 0-79, visit links up to 80. Events added to TremenVR/tools/vr_collect.py: puzzle-76..80-start/done, ch15-start, chapter-15-done, ice-lamp-lit, ch16-offer-view, ch16-pass-tap, keep-15-look, daypass offer keys, vote-croissant/ginger/dumpling/honey. RUNBOOK G8: ch15 friends + Ice House are canon shorts partners.
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 75-friend player (ch14 done) -> Chapter 15 button -> 3 scenes -> bot solved puzzles 76-80 with real canvas taps (4-11 taps each; 2-5 ice lamps per board; wheel on 80) -> 3 end scenes -> ch16 offer -> house 80/80 -> box -> keepsake 15 -> reload keeps 80 + ch15; shop shows Day Pass; fresh player ?s=ig -> title -> puzzle 1 solved (puzzle-1-done, core-done); all new events sent; 0 console errors. Fixed after screenshots: ice lamps too small / looked like signs (bigger, roof + flame); tip text on pale ice at 1280x720 (ice moved below the tip); Ice Lantern too small in the door scene.
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-25 file, no change) - the leak is still traffic before 'open'.
Next: January monthly theme set (Sumikko lesson: house deco + Ranta scarf colour, earned by playing, no harsh limits); shorts with Ice House / ch15 friends ending on the play link; ch16 "The big light"; read daypass intent vs starter when views > 20.

## 2026-12-26 (run 29) - "Snow Month" monthly set (earn a winter look for Ranta + house by playing) + "get the set now $1.99" fake door + strategy case #88 Chiikawa Pocket
Built (index.html, one file, offline):
- Customer value (a reason to come back every day for a month + Ranta looks a little different = "my Ranta"): Dec 26 - Jan 31 every puzzle win (story, Again, daily knock, visitor) gives 1 snowflake, up to 4 a day (no timers, no blocking). 4 = Blue scarf for Ranta (new drawScarf on the lantern top, with a tail; ON/OFF switch; worn only in house + puzzles), 10 = Snowflake garland (paper snowflakes swing in the house window), 18 = Warm mittens (red pair with faces on the floor, hearts). Items stay forever after the month.
- Win card line "+1 snowflake (n) - next item at N"; "New! <item>" card on the way home; Shop button badge with the snowflake count; Snow Month set button at the top of the Star Shop; one auto card the first time.
- Honest fake door: "The whole Snow set now? $1.99. Coming soon. Nothing to pay now. You can still get it all free by playing." (deterministic).
- Events: m01-view(-auto/-shop), m01-flake(-first), m01-get-scarf/garland/mitts, m01-all, m01-new-*, m01-play, m01-wear/off, m01-buy-view/want, buy-intent-m01set, offer-view/tap-m01set (added to TremenVR/tools/vr_collect.py). RUNBOOK G9: the scarf is game-only, CANON unchanged.
- Strategy case #88 Chiikawa Pocket (fans came to "be with" the characters; gems buy outfits).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded, Date mocked; 390x844 + 1280x720): 25-friend player on 12-26 -> auto card -> 5 puzzles solved by bot with real canvas taps -> flakes 1-4, 5th win gives none (daily cap) -> "New! Blue scarf" card -> Ranta wears it in house and puzzle -> Shop badge -> set card -> fake door -> I want this -> wear OFF/ON; 17-flake player on 01-02 -> win -> mittens + set done -> house with garland + mittens; 02-02: no badge, deco stays; fresh player ?s=ig -> title -> story -> puzzle 1 solved (open, first-tap, puzzle-1-done, core-done); 0 console errors. Fixed after screenshots: item icons drew at the card corner (global canvas CSS), scarf looked like a thin headband (thicker knit band + knot), mittens hidden by the Help button at 1280x720, "Only 37 days left" -> "Until Jan 31."
Data: rl open 2, day 3, first-tap 1, src-ig 1, src-th 1 (to 12-25 file, no change) - the leak is still traffic before 'open'.
Next: ch16 "The big light"; shorts with the red mittens / Ice House ending on the play link; read m01-flake per player and buy-intent-m01set vs daypass when views > 20.

## 2026-12-27 (run 30) - Title no-tap rescue (funnel fix: open -> first-tap) + strategy case #90 Hello Kitty Island Adventure
Data first (play_data vr_2026-12-26.json, works.rl): open 3, day 4, title-v2 1, first-tap 1, src-ig 1, src-th 2. Since the last file one new player came from Threads, saw the title hook (title-v2 +1) and never tapped (first-tap +0) -> the biggest leak is title -> first tap.
Built (index.html, one file, offline; customer value = the first 10 seconds explain themselves without reading):
- Title for new players: the cold Mug now shivers with little cold marks above it; after 2 s a drawn hand taps Ranta's body (ripple on each press; it does not cover Ranta's face).
- 5 s with no tap: Ranta hops, grins and looks at the player (title-nudge).
- 9 s with no tap: the game shows the whole idea by itself - Ranta's light goes to Mug, Mug warms (turns red, steam, smile), the light comes back bigger (title-auto). Then it waits: "The light came back! Now you. Tap!" + hand; a tap starts the story (title-auto-tap). Manual taps work as before (title-share, story starts after the payoff).
- Leaving with no tap ever: left-notap / left-notap-auto (pagehide, once per device).
- Events added to TremenVR/tools/vr_collect.py: title-nudge, title-auto, title-auto-tap, left-notap, left-notap-auto.
- Strategy case #90 Hello Kitty Island Adventure (daily gifts to characters with their own likes, friendship opens story, no decay).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): screenshots at 1 / 3 / 5.3 / 9.6 / 12.5 s (hand, nudge, auto payoff, "Now you" card); A) tap at 1.5 s -> title-share -> story -> puzzle 1 solved by bot with real canvas taps (first-tap, puzzle-1-start, puzzle-1-done, core-done); B) no tap -> nudge -> auto -> tap -> story (first-tap, title-auto-tap); C) no tap -> leave -> pagehide hit sent; returning players skip the title as before; 0 console errors. Fixed after screenshots: the hand covered Ranta's face (moved to point at the lower body from the right).
Next: read title-auto / title-auto-tap / left-notap when opens > 10; daily gift to one friend with likes + no decay (case #90); ch16 "The big light"; shorts with ch15 friends ending on the play link.

## 2026-12-27 (run 31) - Friend likes for the daily gift (case #90 Hello Kitty Island Adventure)
Data: no new play_data file (latest vr_2026-12-26: rl open 3, day 4, title-v2 1, first-tap 1, src-ig 1, src-th 2) - already used by run 30 (title rescue). Leak is still traffic before 'open'.
Research: Neko Atsume (no timers, "doesn't make you feel bad for leaving it alone") - already in strategy #5/#39/#56, nothing new added.
Built (index.html, one file, offline; customer value = each friend becomes someone you know):
- Gift button now opens "Pick a gift": Cocoa / Song / Snowflake. Then tap a friend.
- Every friend likes one thing best (warm / song / snow, set by what the friend is: Bell = song, Snow Globe = snow, Mug = cocoa...). The right gift: "<Friend> LOVES it!" and +2 hearts. Any other gift: "<Friend> says thank you!" +1 heart and the friend tells what it likes best. No loss, no decay, a missed day costs nothing.
- Known likes show as a small badge on the friend while choosing who gets the gift (all 3 house layouts). Memory line now opens when hearts pass 3 (also on a +2 jump).
- Events (added to TremenVR/tools/vr_collect.py): gift-pick-warm/song/snow, gift-love, gift-ok, gift-like-known, gift-love-known.
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): 25-friend player -> Gift -> Cocoa -> tap Mug -> LOVES it, bond 2, likes saved; next day -> Song -> cocoa badge on Mug -> tap Mug -> thank you + "likes warm cocoa best", bond 3 + memory; 80-friend layout badges placed on friends; fresh player ?s=ig title tap (open, first-tap, title-share); 0 console errors. Fixed after screenshots: badges floated between rows (moved onto each friend's corner, smaller in 50/80 layouts).
Next: read gift-love-known / gift-like-known when opens > 10; ch16 "The big light"; shorts with ch15 friends ending on the play link.

## 2026-12-28 (run 32) - Friend landing link ?f=<id> (short -> same cold friend on the title) + calmer first session + strategy case #95 On Ice!
Data: play_data vr_2026-12-27.json works.rl = open 3, day 4, title-v2 1, first-tap 1, src-ig 1, src-th 2 (no change vs 12-26). The leak is still traffic before 'open' (IG ~3,500 views/week -> 1 open), then title -> first tap.
Built (index.html, one file, offline; customer value = the person who clicks from the Kettle short meets Kettle, not a stranger):
- ?f=<friend id> (any of the 80 ids; bad ids fall back to Mug): title shows that cold friend shivering, caption "<Name> is cold! Tap Ranta", the one-tap share and the 9 s auto-show warm that friend. Saved as S.fav; the house shows "<Name> is waiting for you. Keep going!" until that friend moves in.
- Events: land-f, land-f-<id>, land-f-share, fav-home (added to TremenVR/tools/vr_collect.py for 30 short-partner ids). RUNBOOK G10: clickable play links use ?f=<id>&s=<network>.
- First-session focus (case #91 Nordcurrent, one goal at a time): the winter visitor card and the Snow Month card (and snowflakes) now start at 3 friends, not 1 - a 2-friend player used to get two pop-ups in a row before "Help Cookie".
- Strategy case #95 On Ice! (the ad = the first minute of the game).
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844 + 1280x720): ?f=kettle&s=th, ?f=donut, ?f=zzz (-> Mug), plain URL: title caption + friend, tap -> share -> fav saved; kettle landing -> story -> puzzle 1 solved by bot through tapPuzzle (open, src-th, title-v2, land-f, land-f-kettle, first-tap, title-share, land-f-share, puzzle-1-start, puzzle-1-done, core-done); 2-friend house: no pop-up, Kettle line above the Help button; 4-friend house: visitor card still comes; 0 console errors. Fixed after screenshots: "waiting in Chapter 12" felt far away for a new player -> "Keep going!".
Next: shorts use ?f= links (G10); read land-f-* vs src-* when opens > 10; ch16 "The big light".

## 2026-12-28 (run 33) - Chapter 16 "The big light" (STAR DOORS beat) + vote pool refill + strategy case #98 Pudgy Party (fail case)
Data: play_data vr_2026-12-27.json works.rl = open 3, day 4, title-v2 1, first-tap 1, src-ig 1, src-th 2 (no newer file, no change). The leak is still traffic before 'open'; the ?f= landing from run 32 waits for short clicks.
Research: #98 Pudgy Party (Pudgy Penguins x Mythical, Aug 2025): 1M installs in the first month, shut down in under a year ("lost millions"); the IP owner moved to a cozy hangout. Lesson: a famous character in a borrowed genre buys installs, not staying - keep Ranta's own act (share light, light comes back) as the loop.
Built (index.html, one file, offline; customer value = the end of the old map's mystery pays off, and the story's promise "shared light comes back" happens on the biggest scale so far):
- After chapter 15 the house button / end modal opens "Chapter 16: The big light" (was a fake door): 3 scenes (the map shows a tall mountain; a very big, very old lantern with its light almost out; "Star doors! Light goes in one door and comes out of the other") -> puzzles 81-85 on a stars + snowy mountain board.
- New beat STAR DOORS: two round star doors (gold pair, pink pair) sit on the light path; light that reaches one door comes out of the other with a chime, a pulse and a moving spark on the dotted arc between them; the tiles that were between them become free decoy tiles. 1 pair on 81-83, 2 pairs on 84-85 (mixed with snow, ice, star pairs, candle). Generator keeps every board solvable; hint skips doors.
- 5 new friends, one trait each: Croissant (rocks like a moon boat), Gingerbread Man (happy jump), Dumpling (warm steam), Honey Pot (honey drip), Big Lantern (old square lantern with a green-gray roof; warm = sparkles; likes songs). Bond memories. House 85 friends (10 x 9 layout, smaller icons); bright twinkling stars in the house window after chapter 16.
- Chapter 16 end: Ranta shares its light (flame 1 -> 0.32 -> 1.35), the Big Lantern wakes up, its light flies to the sky and the stars shine, then a light comes back to Ranta; hook: one little star falls down near the Lantern House. End modal: Chapter 17 Pass fake door + "I want Chapter 17 now!" + vote + movie.
- Keepsake 16 Star door key (box 16/16; a little house on the back = ch17 clue). Vote pool: Croissant, Gingerbread Man, Dumpling, Honey Pot moved into the game (and friends already in the game moved out of the weekly sets) -> Sweet Potato, Little Orange, Chestnut, Tea Bag + Pie, Toast, Pudding, Popsicle, Lunch Box, Egg, Noodle Bowl. Gift links accept 0-84, visit links up to 85.
- Events added to TremenVR/tools/vr_collect.py: puzzle-81..85-start/done, ch16-start, chapter-16-done, door-jump, ch17-offer-view, ch17-pass-tap, keep-16-look, vote-potato/orange/chestnut/teabag, land-f-croissant/gman/dumpling/honey/biglamp. RUNBOOK G11: ch16 friends + Big Lantern are canon shorts partners.
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded; 390x844, 1280x720, 375x667): 80-friend player (ch15 done) -> Chapter 16 button -> 3 scenes -> bot solved puzzles 81-85 with real canvas taps (3-13 taps; 2 doors on 81-83, 4 on 84-85) -> 3 end scenes -> ch17 offer -> house 85/85 -> box 16/16 -> reload keeps 85 + ch16; fresh player ?f=croissant&s=ig -> title shows Croissant -> tap -> puzzle 1 solved (open, src-ig, land-f-croissant, first-tap, puzzle-1-done, core-done); vote modal shows the new set; all new events sent; 0 console errors.
Next: February set (new month = new look); shorts with Croissant / Big Lantern ending on the ?f= play link; ch17 only when real players reach ch15 (content is far ahead of players: max 1 friend done so far).

- 2026-12-28 note from the Plink game task: ranta/index.html calls canvas roundRect 4x with no polyfill. On iOS Safari < 16 / Chrome or Android WebView < 99 that throws ("roundRect is not a function"); in Plink it gave a blank screen. Plink fix = small arcTo polyfill before the game script (see paintparade index.html top, commit e6cbf96). Please check Ranta.

## 2026-12-29 (run 34) - Title leak: was the page even seen? + faster payoff on the title + strategy #100
Data: play_data vr_2026-12-28.json works.rl = open 5 (+2), first-tap 1 (+0), left-notap 3, land-f 2, land-f-cupcake 2, src-ig 3, src-th 3, title-v2 3, NO title-nudge. => both new visitors came from the Cupcake short (?f= link works) and left the title in under 5 s without a tap (nudge fires at 5 s and never fired). Biggest leak = open -> first-tap.
Research: #100 link previews/in-app browsers make fake or dead opens (X preloads pages; IG/TikTok in-app browser).
Built (index.html; customer value = a visitor from a short sees the light come back before they leave):
- Hand now shows at 1 s (was 2), nudge hop at 2.5 s (was 5), the share plays by itself at 4.5 s (was 9) -> "The light came back! Now you. Tap!".
- Diagnostics: open-hid (page opened hidden = preload, not a person), title-seen (first visible title frame), left-notap-s0/s3/s10/s30 (seconds the title was seen before leaving). Added to TremenVR/tools/vr_collect.py.
- Checked the Plink note: Ranta's 4 roundRect calls already go through rr(), which falls back to rect() -> no blank screen on old browsers.
Tested (Playwright chromium, host mapped to ranta46.github.io, abacus stubbed + recorded): 390x844 ?f=cupcake&s=ig wait 7 s (title-seen, title-nudge, title-auto) -> tap -> story -> puzzle 1 board; leave at 1.5 s -> left-notap + left-notap-s3; leave at 7 s -> left-notap-auto + left-notap-s10; hidden open -> open-hid; 390x664 ?f=kettle fast tap -> share; 1280x720; 0 console errors. Screenshots looked fine (hand, cupcake warm, caption fits).
Next: read open-hid / title-seen / left-notap-s* when 5+ more opens: if most are s0 (never seen) the leak is the in-app browser/preload, not the title; if s3, make the first second louder (Ranta already moving the light at 0 s).

## 2026-12-29 (run 35) - BUG FIX: "Tap to go on" did nothing (story -> puzzle 1 leak) + in-app browser / tap-time diagnostics + strategy #103
Data: no new play_data file (latest vr_2026-12-28: rl open 5, first-tap 1, left-notap 3, land-f-cupcake 2, NO puzzle-1-start ever). The one player who tapped never reached puzzle 1.
Found while testing (case #103 Meta Instant Games: "something meaningful in 3-5 s"): every caption/pill (.cap/.tip) inside #ui took pointer events, so tapping the story's "Tap to go on" pill, the title's "Tap to start" / "<Friend> is cold! Tap Ranta" strip or any caption did NOTHING; only taps on the bare canvas worked. Bots tapped the canvas centre, so tests never saw it. This very likely explains first-tap 1 -> puzzle-1-start 0.
Built (index.html): CSS #ui>.tip,#ui>.cap{pointer-events:none} (no caption contains a button; checked all 7 tips). Diagnostics on first open: ua-bot, iab-tt/ig/th(Barcelona)/fb/line/x/none; on first tap on the title: tap1-s1/s3/s5/s10/s30. Added to TremenVR/tools/vr_collect.py.
Tested (Playwright chromium, host mapped, abacus stubbed + recorded; 390x844 + 1280x720): story pill tap advances (story 0 -> 1 -> puzzle) where before it stayed at 0; ?f=cupcake&s=ig -> title tap -> pill taps -> bot solved puzzle 1 with real canvas taps (puzzle-1-start, puzzle-1-done, core-done) at both sizes; IG UA -> iab-ig, Threads UA -> iab-th, taps at 1 / 3.6 / 7 s -> tap1-s1 / s5 / s10; reload + tap where "Tap to start" sits -> house; first frame 0.43-0.75 s at 6x CPU throttle; 0 console errors.
Next: watch first-tap -> puzzle-1-start in the next play_data (should now follow); read iab-* and tap1-* when 5+ more opens; add a pill-tap check to every future test.
