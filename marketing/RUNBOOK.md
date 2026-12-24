# Paint Parade daily posting run (read fully every run)

Owner rules: reply/report in Japanese, conclusion first. On-screen text simple English. No ads, no revenue until the owner says.
Goal and decision rules: ../GOALS.md (money is the only metric; the game itself may change into anything).
Brand: Metricool blogId **7474050** (label still "BolStar"; it now holds the Paint Parade accounts).
Networks: tiktok, youtube (type short, category GAMING, madeForKids false), instagram (REEL), threads, bluesky (text < 300 chars).
Pinterest (account username "chengwujifu", confirmed ours 2026-12-12): board "PaintParade" id 237987230248330375. Post one video pin a day at 18:00 JST,
separate post (providers pinterest only) with pinTitle, pinLink = game URL, pinNewFormat true. No Facebook/X yet.
Game URL: https://ranta46.github.io/paintparade/  - every caption carries it WITH a source tag so we can see which network brings players:
?s=tt (TikTok) ?s=yt (YouTube) ?s=ig (Instagram) ?s=th (Threads) ?s=bs (Bluesky) ?s=pin (Pinterest). Because one post goes to several
networks with one text, use ?s=sv (short video) in the shared caption and the exact tag where a network has its own field (pinLink, YouTube is in the same text).
Instagram: put the URL also as firstCommentText.
TikTok: links in captions/comments are NOT clickable and the bio link needs a Business account (owner switches it). Until then every clip's end card shows
the address "ranta46.github.io/paintparade", and the TikTok title has NO address (12-15 test: titles with the address got 0 views). Bluesky needs the owner to confirm the account email (401 error). Read PREMORTEM.md: every rule there marked RULE applies to every run.

## Every run (daily ~10:10 JST)
1. `cd marketing && node record.js <tmp>/rec 150 normal` (random seed) - real gameplay by the bot.
2. `python3 cut.py <tmp>/rec <tmp>/clips` - 21:40 (prime) slot = the format with the best Instagram views/skip so far (12-14: clear, "So satisfying."; cut.py makes clear + clear2);
   12:20 slot = the format used least in the last 6 posts (explore).
   Never post the same format twice in a row. Formats: clear, combo, legendary, close, fail, climb, quiz (daily = only after we fix time zones). Quiz clips have no A/B/C labels: quiz captions end with "<colour>, <colour> or <colour>? Comment your pick." (colours of the blobs on the belt).
   fail = any real loss (more than 12 px left); close = loss with <=12 px left.
   Prefer clips from a sloppy session when one has a real loss (format close).
3. Upload to repo ranta46/ranta-videos under `paintparade/<YYYY-MM-DD>/`, push, use the commit-SHA raw URL as media.
4. Schedule with Metricool: clip 1 today 21:40 JST, clip 2 tomorrow 12:20 JST. Pinterest: owner confirmed (task prompt 12-14): one video pin tomorrow 18:00 JST every run. Check getScheduledPosts first: never double-book a slot; if a slot is already booked, update that post (updateScheduledPost) with today's fresher clip instead.
   Caption = "<hook>. <one short line>\nPlay free in your browser, no ads: <game URL>\n#paintparade + 3-4 fitting tags + #lanternfold".
   YouTube title = "<hook> #shorts #paintparade".
5. Append to post_log.json: date, slot, format, hook, file.
6. Analytics (Metricool brand 7474050 + GoatCounter /pp/ events): fill the GOALS.md table (actual vs target) in growth_log.md.
7. Improve: ship at least one change per run - to the clips (hook wording, length, format mix: do more of what gets views/shares)
   or to the game (from /pp/ data: drop-off board, return rates). Push game changes to ranta46/paintparade main (GitHub Pages serves it).
   Big changes (new genre / new game) follow GOALS.md decision rules - no permission needed.
8. Funnel check. The cloud cannot reach GoatCounter. Game events also go to public counters (abacus, namespace tremenvr-play, keys pp.v1.<event>),
   which the owner's PC collects every night into github.com/ranta46/TremenVR play_data/vr_YYYY-MM-DD.json under works.pp (cumulative since 2026-12-13;
   diff two days for daily numbers). Read the newest file there. Events: new -> instant -> run-normal -> board-2 -> board-5 -> end -> day/ret-d1. Fix the biggest drop first.
   Monetization-demand signals: revive-short, revive-use, reroll-short, reroll-use, share-card, install-tip/click. Log weekly in growth_log.md.
9. Every 4 weeks (first 2027-01-09): redo PREMORTEM.md with real numbers.
10. If anything fails, still make sure tonight's and tomorrow's slots have a post (reuse a recent clip with a new hook if needed).


## GAME OWNERSHIP (2026-12-22)
The Plink rebuild is owned by the daily "Plink game dev" task (ip/PLINK_GAME_DESIGN.md). This posting task only makes small funnel fixes in index.html and must `git pull --rebase` right before every push. Clips should show the newest Plink game screens once they exist.

## FUNNEL FIRST (owner order 2026-12-22: "if no results, change to a form that gets results")
Fact: ~10,000 views (12-12..12-21) -> 5 players. Views are not the problem; views -> visits is.
Every day ship ONE change aimed only at views -> visits, and judge it by works.pp new/src-* the next days:
- the game name and "search: paint parade game" big on screen for the last 2 s (people search instead of typing URLs)
- Plink says "Play with me! Link in my profile" at the end (voice + caption)
- Threads/Bluesky/Pinterest posts (clickable links) get the clip that won on TT/IG
- Reddit-style "I made this" text posts on Bluesky/Threads with the direct link
- a tiny playable hook: caption challenge "beat my score 187,936" + challenge link (#c-SEED-SCORE) where links are clickable
Owner-only levers (remind in the report until done): CrazyGames upload, link in TikTok/Instagram bio.

## YouTube zero-view rule (added 2026-12-18)
Fact on 12-18: all YouTube Shorts from 12-12 to 12-17 had 0 views (public page shows 0, channel public), while TikTok got 190-340 and Instagram 80-340.
0 views on every short = YouTube is not showing them at all (not a weak hook: a weak hook still gets 10-100 views).
Every run, check YouTube per post (YTVP02, YTVP17, YTVP06 on brand 7474050, and the public count if possible). Never write "data lag" for posts older than 48 h.
While YouTube stays at 0, the YouTube post is its own createScheduledPost (not shared with other networks) and runs ONE change per day, in this order, logging each in growth_log.md:
 1. (from 12-19, top priority) Longer YouTube cut: 20-35 s like Hush (Hush gets 800-1,100 per short through the same Metricool path, so the path is not the main suspect; the clear gap is length: ours are 7-8 s). Stack 2-3 clips of the best format, one hook at 0 s, keep text without URL.
 2. YouTube text without any URL and without "#paintparade" (title = question hook + " #shorts", description = 1 plain sentence). Already applied 12-18 21:40 - keep it.
 3. Category ENTERTAINMENT instead of GAMING, different time (17:xx JST).
 4. One normal (non-Short) 60-90 s best-of video, type "video".
If any change gets views, keep it and tell the owner. If all 4 fail (still 0), report to the owner in Japanese that the channel itself is limited and ask them to check YouTube Studio (Content > Restrictions column, and Settings > Channel > Feature eligibility / phone verification).

## Experiments running
- 2026-12-25 08:41 GAME FIRST SCREEN: new players now land straight ON Ch1 board 1: the Bakery is in colour ("Hue Town loves colour!"), the Grey drains it in 2 s with grey footprints ("Then the Grey came..."), Plink "Hi! I'm Plink!" -> "Help me paint it back!" + TAP ring. Clip idea: open on this 3-second colour -> grey drain as the hook (record with fresh storage, no #rec). Judge cold-start -> tap1 -> board-1.
- 2026-12-25 07:41 NEW GAME SCREENS (Plink Chapter 5 "Misty Hills"): Ch4 end now opens Ch5; intro = grey misty hills + footprints; 6 boards (Fog Road/Zip, Windmill/Stack, Book Tree/Sage, Moon Pond/Finn, Music Box/Tock, First Stage/Dot); END = the grey look-alike puts down a TINY grey hat like Plink's and says "You forgot me." Plink: "My old hat?! Who ARE you?!" (cliffhanger clip; never answer who it is). Record: `node record.js <rec> 110 story 24` (seed 24..29 = Ch5 boards 1..6).
- 2026-12-25 06:41 NEW GAME SCREEN: "Stickers" tile on the Bandstand -> Plink stickers (Hi!, Yay!, Thank you!, Love it!, Wow!, Good night!; 4 unlock with Ch1 boards). "Send this sticker" -> 720x720 picture + ?s=stk link; friends land on Plink "Hi! Your friend sent you my sticker!". Clip idea: "Plink has a face for every mood" - flip the 6 stickers fast, end on "Good night!" + game name.
- 12-25 05:41 (game task): link preview og.png + app icons now show Plink (grey BEFORE -> colour AFTER + 3 members). Use the same look for profile pictures / thumbnails so the bio link, the clip and the preview all show the same Plink face.
- 2026-12-25 04:41 GAME: tap Plink on the Bandstand -> squish, then giggle (^ ^ eyes, "Hee hee! That tickles!"), 7 fast taps = "Tickle star! +1". Clip idea: "Don't tickle Plink..." (tap-tap-tap -> laughing Plink) - pure character clip, no rules needed. Judge plink-poke 12-26..12-28.
- 2026-12-25 03:41 NEW GAME SCREEN: story win card has "Share it - before / after" -> 1080x1350 picture (grey BEFORE -> colour AFTER, resident, Plink, link); friends land via ?s=pic on Plink "Hi! Your friend painted a picture!". Clip idea: show the share picture as the last frame / thumbnail ("I painted it back!"), or use ?s=pic cards on Pinterest/Threads. Judge pic-share / src-pic 12-26..12-28.
- 2026-12-25 02:41 GAME UI: Bandstand home is now one big green Story button + a 3x3 tile grid (Snow Day, Notes, Members, Dress up, Bandstand, Invite, Practice, Daily, Shop) with max 2 red NEW badges; the whole home fits one phone screen. Clips that show the home should show this clean grid (old tall button list is gone).
- 2026-12-25 01:41 NEW GAME SCREEN: "Invite a friend" on the Bandstand (after board 1): Plink "More painters, please!", friend link ?s=fr&r=<id>, friend gets "Hi! Your friend sent you!" + 3 stars, inviter +5 stars + pink "Friend cape" for Plink. Clip idea: "Plink got a Friend cape... because YOU came" / caption CTA "send this to a friend who loves colours". Judge src-fr / invite-send / fr-reward in play_data 12-26..12-28.
- 2026-12-25 NEW GAME SCREEN: clip links with ?s=tt/ig/yt/th/bs land on Plink saying "Hi! You saw me in a video!" then board 1 in one tap (tracked clip-hello). ALWAYS put ?s=<network> on the game link (bio/captions) so viewers get it. Clip idea: end on Plink waving "You saw me? Come play!".
- 2026-12-24 23:41 NEW GAME SCREENS: winter event "Snow Day Parade" (until Jan 7): snow falls on the Bandstand, 3 snow boards (Snowman/Dice, Ice Rink/Revvy, Winter Tree/Penny), finish = free event-only Snow hat on Plink + "small grey footprints in the snow". Timely clip: "Plink got a Snow hat! Only until Jan 7" / grey snowman -> colour. Open via home button 'Snow Day Parade!' (needs Ch1 board 1) or eventMap() in record runs.
- 2026-12-24 22:41 NEW GAME SCREEN: Bandstand Visitors - a member visits Plink every day (camera bubble), tap = polaroid "New photo!"; each visitor loves one thing (Bunting -> Petal, Lanterns -> Finn, Party hat -> Gusty...), 2 secret visitors. Clip idea: "I put up Lanterns... who came?" or "2 secret visitors - can you find them?" (comment bait, never tell the secret combos). Set localStorage pp2: ch1>=1, deco/fit, vis={} to show it.
- 2026-12-24 21:41 GAME UI: story fail card has a yellow "Watch a short ad: +1 slot" (free now, honest "Ads are not on yet") and the win card a small "x2 stars" button. Clips may show the near-miss -> "+1 slot" -> win save (good tension beat); never say ads give anything real.
- 2026-12-24 19:41 GAME UI: win card big button is now "Next: <board> · Help <member>!" and the map has "Play: <board>" on top; grey pictures are greyer (stronger grey -> colour reveal for clips). Clips that show a win card should show the Next button, not the map.
- 2026-12-24 Plink M3 step 5 "Plink's Notes" (game): Bandstand button "Plink's Notes" -> one new clue note a day (14: grey footprints, sad drum, old photo of TWO blobs, "Plink, do you remember me?", two drum majors...). Clips can use one note a day as the daily story beat ("Plink found a clue..." + end card "New note every day in Paint Parade"); never answer who the Grey is.
- 2026-12-24 NEW GAME SCREENS (Plink Chapter 4 "Sunny Harbor"): Ch3 end now opens Ch4; intro = foggy harbor + grey drum beats; 6 boards (Lighthouse/Zoom, Boat Dock/Bibi, Candy Stand/Grabby, Fish Tank/Crystal, Fireworks Boat/Boomer, Drum Stage/Patch); END = the grey look-alike says "...Plink?" and fades in fog, Plink: "It knows my NAME?!" (cliffhanger clip; never answer who it is). Record: `node record.js <rec> 110 story 18`.
- 2026-12-24 NEW GAME SCREEN (Plink M3 step 3): "Dress up Plink" on the home (hats: Party/Flower crown/Crown, Red/Star cape, Gold/Rainbow baton, paid with paint stars); the outfit shows on the Bandstand and on boards. Clip idea: "Pick Plink's look: 1, 2 or 3?" (comment bait) or a makeover before/after. Set it with localStorage pp2.fit={hat:2,cape:2,baton:2} + fitOwn; default clips keep the canon drum hat.
- 2026-12-24 NEW GAME SCREENS (Plink Chapter 3 "Echo Park"): Ch2 end now opens Ch3; intro = glowing grey baton on a dark hill; 6 boards (Lucky Garden/Clover, Skate Pond/Skate, Echo Tunnel/Coco, Prism Fountain/Prism, Park Swings/Linky, Old Bandstand/Blaze); END = a GREY Plink look-alike drops its drum and runs away, Plink: "Wait... It looks like ME?!" (best cliffhanger clip; never answer who it is). Record: `node record.js <rec> 110 story 12`.
- 2026-12-24 NEW GAME SCREENS (Plink M3 step 1): "Decorate the Bandstand" (home button) - spend paint stars (3 per new story board) on roof colour / flags (Bunting, Rainbow) / lights (Lanterns, Stars); Plink cheers "Best bandstand EVER!". Member page has "Share <name>'s card" (1080x1350 card, link ?s=mcard). Clip idea: before/after bandstand makeover, or "Which member are you?" with 3 member cards. Win card now shows +3 paint stars.
- 2026-12-24 NEW GAME SCREENS (Plink Chapter 2 "Market Street"): after Chapter 1 the grey footprints lead to Market Street (intro scene), 6 new grey pictures (Fruit Stand/Nickel, Pepper Stall/Chili, Kite Shop/Gusty, Toy Shop/Mags, Gold Shop/Goldie, Rainbow Bridge/Shelly), chapter tabs on the map, ending cliffhanger: Plink finds a GREY BATON "It looks just like MY baton...". Clips: `node record.js <rec> 110 story 6` records Chapter 2 (seed 6-11). Mystery hook for captions: "Whose baton is this?" (do not answer it).
- 2026-12-24 NEW GAME SCREEN (Plink M2): Practice room on the Bandstand - members practise while you are away, "Collect" beats + shards, a ??? visitor who joins at 10 shards, member Level up. Clip idea: "I left for 3 hours... my parade kept practising" -> Collect -> ??? visitor. Set localStorage pp2.awayT back to show it.
- 2026-12-24 NEW format STORY (Volume Dec 22 "silent looping visual, explanation in caption" 43.7x + POV hook 398x; presskit before/after; Genshin character demo): `node record.js <rec> 110 story 0 0.05` (plays Chapter 1 boards 0..5, holds each join card), then `STARE_CAP="POV: ..." python3 plink.py <rec> <out> story <secs> "<HOOK>" <first_story_board> <n>` + loudnorm. Grey picture -> colour with "BOARD: N grey left" counter, Plink's story lines, "<resident> joins the parade!", "Who IS the Grey?", end card. Tests: 12-24 21:40 26.6 s vs 12-25 12:20 13.6 s; YT 12-25 17:40 33.6 s. Judge at 48 h: IG skip vs 62.5% (stare-reveal), TT vs median 163.5, likeability.
- 2026-12-24 FUNNEL: own "I made this" posts on Threads (?s=th) and Bluesky (?s=bs) with the clickable link, 12-25 08:10. Judge src-th / src-bs in play_data 12-25..12-27.
- 2026-12-24 RESULT: GAME OVER as the first frame dropped on IG (skip 85-89% on 3 of 3). Calm Plink on TikTok is slow, not dead: stare-fail 35 at 12 h -> 137 at 36 h.
- 2026-12-24 YouTube rule: all 4 steps done, Metricool still lists no YT video after 12-19 -> owner asked (report) to check YouTube Studio (Restrictions column, Feature eligibility / phone verification) and read the views of the last 7 shorts. Keep posting one own YT short a day meanwhile.
- 2026-12-23 NEW GAME SCREENS (Plink story M1): intro (Hue Town goes grey, "I am Plink!"), Chapter 1 map, grey picture boards that turn to colour as you pop (record with __bot.story(0..5) in #rec), resident joins card, Plink's Bandstand home, 30 parade members. Clips should show the grey->colour repaint and Plink's story; game name now "Plink! Paint Parade".
- 2026-12-23 FLASH format (Volume Dec 21 2026 "flash the payoff, then cut back", ~15x): `python3 plink.py <rec> <out> flash-fail|flash-reveal <secs> "<ALL CAPS HOOK>" <first_board> <n_boards> [seed]` then loudnorm.
  1.5 s payoff (GAME OVER / last pixel) + quiet Plink line, "10 SECONDS EARLIER" card, calm boast, run, payoff. Tests: 12-23 21:40 flash-fail 28.6 s, 12-24 12:20 flash-reveal 14.6 s. Judge at 48 h: TT vs calm opens (54/53/35) and loud (255/168); IG skip vs 67-75%.
- 2026-12-23 FUNNEL end card (views -> visits): every plink.py clip ends with 2.6 s "PAINT PARADE / search: paint parade game / address" + Plink "Search Paint Parade!" (ENDCARD=0 to disable). Captions add 'or search "paint parade game"'. Judge: works.pp new + src-* 12-24..12-26 vs +2/day.
- 2026-12-23 RESULT calm opens on TikTok: smug-fail 54, smug-clear 53, stare-fail 35 (12 h) vs scream Plink 255/168, pre-Plink ~250. IG flat (~150), stare avg watch 5.5 s (best). Pure calm/silent opens paused; calm Plink only after a payoff frame (flash).
- 2026-12-23 GAME: 7 new, 0 board-1 ever. tap1 was never collected (missing in TremenVR tools/vr_collect.py, added today - owner's PC must use the updated collector). First-tap cue made big (pulsing ring + arrow + "TAP!"). Judge tap1/new and board-1/new in the next play_data.
- 2026-12-22 RESULT smug vs scream open: smug-fail IG skip 66% vs scream 81% / 88% -> calm/deadpan open is the default; scream open at 0 s dropped until 2027-01-05 (screams mid-clip OK). TT for smug-fail only 41 at 12 h (TT always starts slow: 33-40 at 12 h, 250+ at 36 h) - re-check 12-23.
- 2026-12-22 PLINK STARE format (ppl.studio Dec 2026 "silent face caption", 74.5M): `STARE_CAP="<POV CAPTION>" python3 plink.py <rec> <out> stare-fail|stare-reveal <secs> "<ALL CAPS HOOK>" <first_board> <n_boards> [seed]` then loudnorm.
  Plink big (R 132), deadpan eyelids, silent; caption across the middle 0-3.3 s; silent glance at the last pixels; one quiet line on the final board / payoff ("...come on.", "...pop it." / "...one more parade."). Tests: 12-22 21:40 stare-fail 24 s, 12-23 12:20 stare-reveal 13 s. Judge at 48 h vs smug-fail (IG skip 66%, TT views) and 7-day median (TT 231 / IG 135).
- 2026-12-22 SAFE ZONE (PixelPlot): Plink now sits left with feet at 76% height in every plink.py mode (was bottom-right under the TikTok buttons/caption). Watch IG skip and avg watch.
- 2026-12-22 YouTube rule step 4 scheduled: 12-23 17:40 normal video (type "video") 75 s, ENTERTAINMENT. Note: Metricool analytics stopped listing our YT videos after 12-19 12:20 although the planner shows them PUBLISHED with public URLs; only the 12-18 12:20 shared short shows 2 views. If step 4 shows nothing by 12-25 -> ask the owner to read YouTube Studio views for the last 7 shorts (only the owner can see them).
- 2026-12-22 GAME check: emulated new iPhone player from ?s=tt with clumsy taps fires new -> instant -> run-normal -> tap1 -> board-1 (board-1 path works after the 12-19/12-20 fixes). No new real player since 12-20 (works.pp 12-21 unchanged), so the bottleneck is views -> visits, not board 1. No game change today.
- 2026-12-21 PLINK SMUG format (Volume Dec 2026 "earnest setup -> deadpan punchline", ~35x): `python3 plink.py <rec> <out> smug-fail|smug-reveal <secs> "<ALL CAPS HOOK>" <first_board> <n_boards> [seed]`.
  Calm boast at 0 s (no scream, no cold open), live counter, panic lines mid-clip, deadpan end ("...one more parade." / "Told you."). Then loudnorm: `ffmpeg -i in.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k out.mp4` (raw clips were -23 dB mean).
  Tests: 12-21 21:40 smug-fail 22 s, 12-22 12:20 smug-clear 10 s. Judge at 48 h vs scream opens (12-20 21:40, 12-21 12:20): IG skip (scream 81%), TT views vs median 244, likeability. Winner opens every Plink clip.
- 2026-12-21 YouTube rule step 3 applied: ENTERTAINMENT + 17:40 JST (12-21, 12-22). Step 1 (30 s) and 2 (no URL) gave nothing: Metricool lists no YT post after 12-18 12:20. If still nothing on 12-23 -> step 4 (one 60-90 s normal video, type "video").
- 2026-12-21 GAME `tap1` event (first real pointer tap, once per player). Funnel to read: new -> instant -> tap1 -> board-1. If tap1 << new: people leave before touching (fix the first screen / first 2 s); if tap1 ~ new but board-1 0: board 1 is still unclear.
- 2026-12-20 PLINK COMMENTARY (plink.py, owner order: every clip is Plink): `python3 plink.py <rec> <out.mp4> reveal|fail <secs> "<hook>" <first_board> <n_boards> [seed]`.
  Needs the fixed voice (ip/PLINK.md "Voice": download voice-en-us-amy-low from the rhasspy/piper GitHub release v0.0.2 into /home/claude/voices/, pip install piper-tts cairocffi).
  Tests: 12-20 21:40 reveal 24 s vs 12-21 12:20 fail 13 s (TT/IG); YT 31 s / 26 s. Judge at 48 h: views vs median TT 218 / IG 130, IG skip vs 70% (reveal without voice), likeability (Plink comments + shares + saves + follows per 1,000 views; baseline ~0).
  If Plink clips beat the no-voice clips on 2 posts, Plink commentary is the only format; cut.py/reveal.py stay only as fallback.
- 2026-12-20 GAME board-1 leak: 4 new, 5 runs, 0 board-1 clears. Emulated new player got stuck with the last blob in a slot. Fix: slot blobs auto-fire when all columns are empty (+ Plink "Slot blobs, GO!"). Judge board-1 / new in the next play_data (target >60%).
- 2026-12-19 NEW FORMAT reveal (reveal.py): whole board(s) to 0 with a live pixels-left counter, payoff-first, no ident/end card, lowercase caption asking for the send.
  Length A/B on TT+IG: long 22 s (12-19 21:40) vs short 11 s (12-20 12:20). Judge at 48 h on views, IG avg watch % (IGRE24/length), skip (IGRE30). Bar to beat: 7-day median TT 209 / IG 124.
  If reveal beats clear on 2 posts, it becomes the prime format and cut.py formats move to explore. Make reveal: `SEG=<board idx> python3 reveal.py <rec> <out.mp4> <secs> "<hook>" <n_boards>` (record.js now logs pixels-left).
- 2026-12-19 YouTube rule step 1 applied: 30 s (12-19 21:40, "Can it reach 0 before the rows win?") and 22 s (12-20 12:20) reveal shorts, own posts, no URL. Step 2 result: 12-18 21:40 short (bTrNjTBOZAg) has no data in Metricool (YT list stops at 12-16 12:20); public count not readable from the cloud. If both long shorts are still 0 / missing on 12-21, go to step 3 (ENTERTAINMENT, 17:xx JST).
- 2026-12-19 GAME funnel fix: 3 of 3 new players (12-13..12-18) started a run but none cleared board 1 (0 board-1, 0 end). First-ever board is now a 32-px mini heart (~4-5 taps, cleared in ~10 s with clumsy taps vs 90 px / 12-17 s for the bot). Judge: board-1 / new in the next play_data files (target >60%).
- 2026-12-18 address from frame 1: first real funnel data = 2 players from ~2,800 views (0.07%); avg watch 1.4-4 s so the end-card address is rarely seen. cut.py now shows "free game · ranta46.github.io/paintparade" under the hook for the whole clip. Judge on play_data `new` + `src-*` over the next 3 days; if still ~0, ask the owner for bio links (TikTok Business, Instagram). Legendary: skip 93-94% twice -> explore slot skips legendary.
- 2026-12-17 hook fatigue: "The rows got me on board N." used 3x -> IG 339 -> 76 -> 99 views, skip 65% -> 86-88%. Rule: never reuse the exact same hook text 2 posts in a row of the same format; prime = clear unless fail has a NEW hook and clear was used last. Judge new fail hooks on the next fail post.
- 2026-12-16 clip length: IG avg watch 1.2-3.9 s on ~9.5 s clips. cut.py now makes clear/fail/combo ~7 s (+1 s ident). Judge on the next 3 posts by IGRE24/IGRE26 ratio and IGRE30 vs older posts; keep shorter if skip or watch-% improves.
- 2026-12-14 format exploit/explore: IG clear 606 views vs legendary 95 / quiz 159. Prime slot runs the best format; re-rank weekly from IGRE23/IGRE30.
- RESULT 2026-12-15 (TikTok reach test): posts WITHOUT the address in the TikTok title got 188 and 21 views; the 3 posts WITH it got 0. Rule from now on: the TikTok title
  NEVER contains the URL/address (the end card shows it). Shared caption text still has the URL (TikTok uses tiktokData.title).
- 2026-12-15 format re-rank (IG+TT views per post): fail 525 > clear 317 avg > quiz 163 > legendary 106 -> prime slot = fail when the session has a real loss, else clear.
- 2026-12-13 TikTok reach test (done, see result above): post 12-12 got 0 views (Instagram same clip: 526 views). Hypothesis: a URL in the TikTok caption/title limits reach on a new
  account. For the next 3 TikTok posts (14 12:20, 14 21:40, 15 12:20) put NO address in the TikTok title (the address stays on the video's end card). Compare TikTok views (TKPO07) with
  the posts that had it. Keep whichever wins and write the result here.
- 2026-12-13 Instagram first reel: 526 views, avg watch 3.5 s of ~10 s, 64% skipped in the first 3 s, 0 likes. -> the opening must stop the thumb:
  cold-open payoff (now in cut.py) and hook text in the first frame. Track IGRE30 (skip rate) per format; target under 50%.

YouTube test 0 (2026-12-18): Studio shows no restrictions on the channel. The owner may upload 1 short (pp_clear2 of 12-18) natively from the YouTube app,
title "Wait for the last pixel #shorts". Compare its views at 48 h with the Metricool uploads. If the native upload gets views and API uploads stay at 0,
tell the owner: YouTube posting must move to native upload (owner uploads a daily file we send) or a different upload path.
