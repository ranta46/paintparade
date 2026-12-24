# Ranta's Lantern House - game design v1 (2026-12-22)
TITLE (decided 2026-12-23): "Ranta's Lantern House" (character name first; "Little Lights"/"Lantern" titles already exist). Use it on the title screen, <title>, share text.
MONEY (2026-12-23, owner): implement TremenVR/UNIT_ECONOMICS.md - shared monetization events, the offer ladder (rewarded ads -> starter pack -> chapter pass -> cosmetics -> season pass -> supporter), honest "Coming soon" fake-door offers that record buy-intent with the price, and cohort retention keys. Every Sunday run, report the ad-spend checklist values (D1, D7, offer-tap rate, intent by price) in Japanese.
Strategy: /TremenVR/GAME_IP_STRATEGY.md. Character canon: TremenVR/ranta/CANON.md (Claude may evolve it from data).
URL: https://ranta46.github.io/paintparade/ranta/  (moves to its own repo when the owner creates one)

## Why this design (data + cases)
- Our data: Ranta shorts about cold winter objects (mug, mitten, cookie) get 1,100-1,200 IG views; other topics 110-240.
- Cut the Rope: a cute character who needs help makes the puzzle matter. Neko Atsume: visitors while you're away + collection.
- Talking Tom: live with the character, earn mostly from rewarded ads. Cookie Run: fair shards, episodic story.

## Core loop (2-3 min)
1. A cold little friend appears (mug, mitten, cookie, teacup, snow globe...). It shivers and dims.
2. Light puzzle: guide Ranta's glow to the friend. Grid of tiles; tap tiles to rotate light paths (pipe-style) or slide mirrors; snow tiles block, candle tiles boost. 20-60 s.
3. Light reaches the friend: it warms up, smiles, a tiny joke happens, Ranta gets its light back (canon: shared light returns).
4. Reward: the friend's "warmth star" + the friend moves into Ranta's Lantern House.

## Home: the Lantern House
- Ranta floats in the middle; tap = bounce/blink; long-press = Ranta hugs the camera.
- Every helped friend lives here and idles with small animations (collection = share moment).
- Away loop: while the game is closed, friends invite visitors; next day a new cold friend waits at the door.

## Story: "Who took the town's lights?"
- Each chapter = 5 friends + 1 story scene (still images + one-line English captions, A1-A2).
- Open mystery: someone is collecting the town's lights; Hoshi (a star friend) leaves a clue after each chapter.
- New chapter weekly; the daily Ranta short = today's friend.

## Monetization hooks (off until the owner sets up accounts)
- Rewarded ad: "Need a hint?" / "Warm a second friend today" / double stars.
- Cosmetics: Ranta flame colours, scarves, house decorations.
- Chapter pass: early access to the next chapter.
- Fair collection: rare friends via star shards (deterministic), never pay-to-win.
- Track demand now: events hint-want, extra-want, shop-open.

## Milestones
M1 playable slice: 1 house screen + 10 light puzzles + 10 friends + chapter 1 intro scene + save (localStorage) + tracking.
M2 away loop + daily friend + share card (done 12-24). M3 chapter 2-3 + cosmetics shop (soft currency only) (done 12-24: ch2 ice, ch3 dark tower + Dusk, star shop). M4 monetization when the owner says. Gift link "Send a little light" (done 12-24, Sky lesson). Light walk away loop (done 12-24 run 5, Tsuki/Finch lesson: after the daily gift Ranta walks out for 2 h / until tomorrow and brings back a diary page; 12 pages, pages 5+10 hint at the dim far star). Ch4 "Hoshi's star" (done 12-24 run 6: STAR PAIRS beat, 5 friends incl. Big Star, chapter-end Chapter Pass fake door = Monument Valley lesson: sell the next chapter to finishers at the chapter end). "House lights up" movie (done 12-24 run 7: Share -> Make a little movie, 6 s 9:16 MP4/WebM recorded in the browser, friends warm one by one, Ranta's flame 1 -> 0.32 -> 1.35, end card with play URL ?s=clip; Unpacking lesson). Ch5 "The letter" (done 12-24 run 8: PAPER tiles = pieces of the wet letter on the path, each lit piece sounds and each win card shows more of the letter; 5 friends Mailbox, Ice Skate, Earmuffs, Paper Plane, Letter; sender = a little lighthouse by the sea; chapter-end Chapter 6 Pass fake door + "Make a movie of my house"). Ch6 "The lighthouse" (done 12-24 run 9: BOAT tiles = lost boats wait on the light path, each lights its lamp + chimes as soon as the light reaches it = mid-puzzle progress feedback; sea board; 5 friends Seashell, Buoy, Bottle, Little Boat, Lighthouse; house goes to 6 columns; ch7 hook = a little gray feather; chapter-end Chapter 7 Pass fake door + movie). Ch7 "The gray feather" (done 12-24 run 10: WIND tiles spin by themselves, light can not pass a spinning tile, tap to stop it at the right time = first timing beat; windy hill board; 5 friends Pinwheel, Kite, Acorn, Birdhouse, Little Bird; house 7 columns; ch8 hook = Little Bird's family flew away; chapter-end Chapter 8 Pass fake door + movie). Ranta reactions (done 12-24 run 11, Pusheen's Place lesson: tap Ranta = look/surprise/joy/shy in turn, 5 fast taps = THE SHARE with the player, +1 star once a day; eyes follow your taps in puzzles). Next content: ch8 "Little Bird's family" with one new beat. Ch9 "Under the snow" (done 12-25 run 13: BELL row tiles). Ch10 "The far town" (done 12-25 run 14: LAMP + SHUT tiles = light opens the town step by step; 5 friends Window, Hot Water Bottle, Gingerbread House, Toy Train, Street Lamp; house 10 columns; ch11 hook = something big asleep on a roof; Chapter 11 Pass fake door). Weekly vote (done 12-25 run 15, Sumikko Gurashi lesson: fans vote the next friends in): house 'Vote' button (after 3 friends, once a week, +1 star) + end-of-content modal; 3 cold objects per week (4-week pool of 12); events vote-open / vote-<id> / vote-from-end; votes pick the next shorts partner and the next chapter's friends.  Ranta's box (done 12-25 run 16, Unpacking + "Making Collectibles Count": 1 keepsake per finished chapter, own sound + ambiguous clue line, +1 star first look, NEW badge; clues point at the ch11 sleeper). Ch11 "The big sleeper" (done 12-25 run 17: FUR tiles turn on each breath unless lit = build the path from the light; 5 friends Chimney, Night Cap, Pillow, Wool Ball, Big Gray Cat; the ch1 thief = a cold big gray cat with the bag of lights; ch12 hook = one tiny blue light that is not from the town; Chapter 12 Pass fake door). Link card + home icon (done 12-25 run 18: og.jpg 1200x630 + twitter card, favicon/apple-touch/512 icons, manifest start_url ?s=home, events home-install/home-open; story "Tap to go on" pill). Visit my house (done 12-25 run 19, Pocket Camp kudos + Neko Atsume 2 lesson: Share -> "Invite a friend to my house" link ?s=visit&v=<friends>&d=<deco>&h=<house id>; the friend sees your house read-only and taps "Leave a little light" (+1 star for them); the light comes back to you as stars on your next open (abacus key rl.v1.lights-<id>); new visitors land on a full warm house, then "Make my own house").
