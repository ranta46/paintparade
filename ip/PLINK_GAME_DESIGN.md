# Plink! Paint Parade - rebuild design v1 (2026-12-22)

> TOP RULE (owner 2026-12-25): the purpose is to maximise the customer's experience value. Read https://github.com/ranta46/TremenVR/blob/main/CUSTOMER_VALUE.md (the whole journey: finding us, first minute, use, paying, after buying, staying, sharing) and do at least one customer-value improvement per run.
TITLE (decided 2026-12-23): "Plink! Paint Parade" (keeps the Paint Parade name already used on all social accounts, puts the character first). Use it on the title screen, <title>, share text, og tags and the portal copy.
MONEY (2026-12-23, owner): implement TremenVR/UNIT_ECONOMICS.md - shared monetization events, the offer ladder (rewarded ads -> starter pack -> chapter pass -> cosmetics -> season pass -> supporter), honest "Coming soon" fake-door offers that record buy-intent with the price, and cohort retention keys. Every Sunday run, report the ad-spend checklist values (D1, D7, offer-tap rate, intent by price) in Japanese.
Strategy: /TremenVR/GAME_IP_STRATEGY.md. Character: ip/PLINK.md (Claude may evolve it from data, even a redesign).
Owner's order: the game is now built AROUND Plink; Plink's story drives revenue (IAP + ads). Same URL.

## Why (data + cases)
- Our data: 10k+ views -> 5 players; a puzzle with a side mascot gives no reason to come to THIS game.
- Cut the Rope: the character's need is the reason to solve the puzzle. Cookie Run: collect characters via fair shards + episodic story.
- Talking Tom: a home with the character + rewarded ads. FNAF: one open mystery fans discuss. Angry Birds: don't dilute, don't pay-to-win.

## Story: "The Grey"
The Grey drained all colour from Hue Town. Plink, drum major of the Paint Parade, marches district by district to bring colour back.
Each district = a chapter (5-8 boards + a story scene). Open mystery: who or what is the Grey? (it leaves grey footprints in every chapter).

> DATA RULE (2027-01-01 deep analysis 4, NO DEAD TAPS): a naive first-time player taps where the tutorial points (the picture: 'Tap anywhere', TAP TO PAINT). Before today only the first tap there worked; 60 more taps did nothing (headless test), and the only real new tapper of 12-31 left mid board 1 (b1-half -> left-b1). RULE: on boards 1-2 of any new chapter/mode every tap on the screen must do something visible (send a useful blob, or Plink points to what to tap); no new screen may add a tap target without a fallback for taps that miss it. Shipped 01-01 (tap-any2, dead-tap). Judge: ch1-board-1 / tap1 and left-b1 over 7 days.

## Core loop
- Keep the proven conveyor colour-pop puzzle (boards = grey pictures of Hue Town to repaint).
- Each board starts with a district resident's problem (Plink line), ends with that spot repainted and the resident joining the parade.
- The 30 powers become 30 PARADE MEMBERS (blob characters with names/personality). You collect them with fair shards and take 3 into each board. Synergies = friendships.
- Endless mode stays as "Parade Practice" for score chasers + daily challenge.

## Home: Plink's Bandstand
- Plink in the middle (tap = reaction, voice lines); members you collected march around; dress-up (hats, batons, colours).
- Away loop: members practise while you're away -> come back to collect "beat points" and see a new resident waiting.

## Monetization hooks (off until the owner sets up accounts)
- Rewarded ads: revive (already tracked as demand), reroll, double beat points.
- Cosmetics for Plink and members; chapter pass; member shards (deterministic, no pay-to-win).
- Demand events now: revive-want, reroll-want, shop-open, member-want.

## Milestones
M1: story frame (intro scene + chapter 1 map with 6 boards that are grey pictures), resident lines, members collection screen (powers re-skinned as members), Plink's Bandstand home. Keep endless mode reachable.
M2: shards + member levels, away loop (DONE 12-24: Practice room), chapter 2 (DONE 12-24: Market Street, grey-baton cliffhanger). Rule: story is never sold; money buys boosts/cosmetics/early access only. M3: cosmetics (soft currency) + share cards per member (DONE 12-24 step 1: paint stars, Decorate the Bandstand, member cards), chapter 3 (DONE 12-24 step 2: Echo Park, grey look-alike Plink runs away -> Chapter 4 hook), Plink outfits (DONE 12-24 step 3: Dress up Plink, hats/capes/batons for paint stars, Outfit Pack fake door), chapter 4 (DONE 12-24 step 4: Sunny Harbor, hardest board last, the grey look-alike says "...Plink?" -> Chapter 5 hook). Daily beat (DONE 12-24 step 5: "Plink's Notes" - one new clue note per visit day after Ch1 board 1, 14 notes, never sold, missed days never lost). Funnel polish (DONE 12-24 19:41: Next-first win card, Play-first map, greyer grey). Rewarded-ad fake door (DONE 12-24 21:41: fail card +1 slot, win card x2 stars, free + honest, ad-offer/ad-want tracking). Bandstand Visitors (DONE 12-24 22:41: one member visits per day, each loves one decor/outfit, 2 secrets, photo album 12, Neko Atsume lesson). Invite a friend (DONE 12-25 01:41: ?s=fr&r=<id>, +5 stars per friend + Friend cape, +3 stars for the friend; Among Us lesson). Home v2 (DONE 12-25 02:41: big Story button + 3x3 tiles, max 2 NEW badges, fits one screen; Capybara Go lesson).  Before/after share (DONE 12-25 03:41: win card "Share it", 1080x1350 grey->colour picture + member + Plink, ?s=pic greeting; Wordle lesson). Plink face first (DONE 12-25 05:41: og.png link preview + icons 180/192/512 + manifest "Plink"; KOCCA SNS-character lesson). Chapter 5 (DONE 12-25 07:41: Misty Hills, 3 last members Zip/Stack/Sage + 3 old friends, tiny grey hat "You forgot me." -> Chapter 6 hook; Chapter 6 Pass fake door). Keep my parade (DONE 12-25 10:41: save link #save-<code> in Settings + one-time nudge for in-app browser players; GAME_IP_STRATEGY #69). Plink helps (DONE 12-25 11:41: free easy try +2 slots after 2 fails on a board, never sold). Story so far (DONE 12-25 13:41: new-day recap card + Continue into the next board). Fan vote (DONE 12-25 15:41: "You choose Plink's story!" Chapter 6 vote, 3 choices, live result bars, ?s=vote; Chapter 6 follows the winner). Victory parade (DONE 12-25 16:41: Ch1 end = Plink leads the 6 won members across Hue Town, tap to cheer; GAME_IP_STRATEGY #81). Growing parade (DONE 12-25 17:41: Ch2-5 ends open with ALL members won so far marching behind Plink, "Our parade is N long now!", then "Wait... what is that?" -> the cliffhanger; GAME_IP_STRATEGY #83). M4: monetization when the owner says.
EVENTS (12-24): dated seasonal events on the Bandstand; first = Snow Day Parade (Dec 24 - Jan 7, 3 boards, free event-only Snow hat). Pattern: free event cosmetic always; later a paid deluxe track may sit beside it (GAME_IP_STRATEGY #41).
