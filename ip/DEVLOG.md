# Plink! Paint Parade - dev log

## 2026-12-23 - M1 story slice (live in index.html)
Built:
- New players: 2-page story intro (Hue Town loses its colour to the Grey -> "I am Plink!") -> Chapter 1 board 1 at once (story-start, instant kept).
- Chapter 1 "Hue Town": 6 grey-picture boards (Bakery, Flower Shop, Ice Cream Cart, Fish Pond, Painter House, Clock Tower). Pixels show grey-tinted; every pop repaints that spot in full colour, so the picture turns from grey to colour. No creeping rows in chapter 1. Plink says the resident's problem; the resident joins the parade on clear (ch1-board-N; board 1 also fires board-1 to keep the funnel). Map with grey footprints on the next board. Fail screen "One more parade!" (ch1-fail-N).
- Chapter end: Hue Town in colour + grey footprints leaving town, "Who is the Grey? Chapter 2: coming soon" (ch1-done, ch2-want), then a one-time Starter Pack fake door.
- 30 powers = 30 named parade members (Bun, Petal, Scoop, Finn, Dot, Tock, ...), each with colour, accessory and a line. Members screen + detail (member-view), "I want this member!" for locked ones (member-want). Team of 3 members gives their power in story boards. Practice power cards now show the member name; picking one = that member joins. Old players get the members they already used.
- Plink's Bandstand home (home-open): animated bandstand, tap Plink for lines, collected members march around. Buttons: Story, Parade Practice (old endless mode), Members, Shop, Daily, plus old streak/packs/album.
- Shop fake door (shop-open, offer-view/tap, buy-intent, price-tier): Starter $0.99, Chapter 2 Pass $2.99, Supporter $4.99. Honest "coming soon, no payment is taken".
- Title now "Plink! Paint Parade". Collector: TremenVR tools/vr_collect.py pp list has all new events. REC bot: __bot.story(i) starts a story board for clips.
Tested (Playwright, chromium, 390x844 + 1280x720): intro -> board 1 cleared by a tapping bot on both sizes, map, board intro, members, locked member, shop, thanks, chapter 6 win, chapter end, starter offer, practice; #rec bot path; 0 console errors.
Next: watch story-start -> tap1 -> ch1-board-1 -> ch1-done -> ret-d1 and fix the biggest leak; then M2 (shards + member levels, away loop at the Bandstand, Chapter 2 teased by the footprints).

## 2026-12-24 - M2 step 1: Practice room (away loop), shards, member levels
Built:
- Practice room on the Bandstand home: while you are away (10 min to 8 h cap) members practise -> beats (10/h per member) + shards; a "Collect" button moves above Story when ready (away-collect). Empty state says "Come back later!" (D1 reason).
- Visitor: a locked practice-only member (shown as ???) comes to watch; every collect gives it a shard; 10 shards -> "Join with 10 shards!" (visitor-see, member-unlock). Deterministic path to all 30 members, no luck wall (Cookie Run shards).
- Member levels 1-3 (capped by the power's max stack): 5 shards + 100 beats, then 10 + 250 (member-lvl). Team member power in story = its level. Story clears give +1 shard to each team member, +2 to the resident on replays.
- Rewarded-ad fake door "Double beats (ad)" -> double-want ("Ads are coming soon").
- vr_collect.py pp list: away-collect, visitor-see, member-lvl, member-unlock, double-want.
Research: Focus Friend (companion works while you're busy; boosts speed up, never skip) -> GAME_IP_STRATEGY #13.
Tested (Playwright chromium, 390x844 + 1280x720): first load, returning home 3 h away, collect, double-want, member level up, shard join; record.js story bot cleared board 1 (3 boards in 50 s); 0 console errors.
Data: play_data 12-23 still pre-M1 (7 new, no story events yet) - no leak to fix yet.
Next: Chapter 2 (new district, 6 boards, the Grey's footprints, new residents) + read first story funnel (story-start -> tap1 -> ch1-board-1 -> ch1-done -> ret-d1).

## 2026-12-24 (PM) - M2 step 2: Chapter 2 "Market Street"
Built:
- Chapter 1 end now opens Chapter 2 ("Follow the footprints!"); Story button says "NEW! Follow the grey footprints". Intro scene: Market Street grey, footprints walk in (ch2-start).
- 6 new grey-picture boards (difficulty 2-4): Fruit Stand (Nickel), Pepper Stall (Chili), Kite Shop (Gusty), Toy Shop (Mags), Gold Shop (Goldie), Rainbow Bridge (Shelly). Same repaint + resident-joins format (ch2-board-N, ch2-fail-N). Map has Chapter 1 / Chapter 2 tabs.
- Cliffhanger end (ch2-done): Plink finds a grey baton under the bridge: "Wait. It looks just like MY baton..." -> "I want Chapter 3!" (ch3-want). Open mystery feeds theories (FNAF), not answered.
- Chapter 2 is free; the shop fake door is now "Chapter 3 Pass $2.99" (same event ids). Story progress is never sold (Gardenscapes rule, GAME_IP_STRATEGY #17).
- Code: chapters are data (CHS list), so Chapter 3 = one new array + one end scene. Visitors never pick a chapter resident. record.js: `story 6..11` records Chapter 2.
- vr_collect.py pp list: ch2-start, ch2-board-1..6, ch2-fail-1..6, ch2-done, ch3-want.
Research: Gardenscapes / Lily's Garden (stars from levels buy story, money only buys boosts) -> GAME_IP_STRATEGY #17.
Tested (Playwright chromium, 390x844 + 1280x720): Ch1 board 1 cleared by bot; Ch2 intro, all 6 Ch2 boards cleared by a greedy bot on both sizes, win cards, map tabs, chapter end, shop, member page; record.js story 6 run; 0 console errors.
Data: play_data 12-23 has no story events yet (M1 went live late 12-23) - no leak to fix yet.
Next: read the first story funnel (story-start -> tap1 -> ch1-board-1 -> ch1-done -> ch2-start -> ret-d1) and fix the biggest leak; then M3: paint stars from boards -> Bandstand cosmetics (soft currency), share card per member.

## 2026-12-24 (evening) - M3 step 1: paint stars -> Bandstand decor, member share cards
Built:
- Paint stars (soft currency, never sold): +3 for a first story clear, +1 for a replay or a practice board. Old players get 3 per board already painted. Win card shows "+3 paint stars".
- "Decorate the Bandstand" screen (deco-open): 3 slots x 3 styles - Roof (Red/Sky/Gold), Flags (None/Bunting/Rainbow), Lights (None/Lanterns/Stars), 5-12 stars each (deco-buy-roof/flag/lamp). Live preview; Plink cheers on each buy. Home button shows "NEW thing to buy!" when you can afford one. Decor shows on the home Bandstand.
- Member share card (member-share): 1080x1350 card with the member, name, line, Plink, "My parade member! Who is yours?" + link ?s=mcard (src-mcard). Native share on phones, Save button elsewhere.
- Fix: Reset progress now reloads the page (old code left member/shard state undefined).
- vr_collect.py pp list: deco-open, deco-buy-roof/flag/lamp, member-share, src-mcard.
Research: Duolingo / Duo (mascot personality as the social channel, clips point back to the in-app habit) -> GAME_IP_STRATEGY #20.
Tested (Playwright chromium, 390x844 + 1280x720): fresh intro; bot cleared Ch1 board 1 (stars 3); decorate screen buy/use, home with decor variants, member page + share card render; 0 console errors.
Data: newest play_data (12-23) has no story events yet - no leak to fix.
Next: read story funnel once data arrives (story-start -> tap1 -> ch1-board-1 -> ch1-done -> ret-d1) and fix the biggest leak; then M3 step 2: Chapter 3 (who holds the grey baton?), more decor slots.

## 2026-12-24 (night) - M3 step 2: Chapter 3 "Echo Park"
Built:
- Chapter 2 end now opens Chapter 3 ("Find the grey baton's owner!"); Story button "NEW! Who has the grey baton?". Intro: dark hill, glowing grey baton, footprints up to the old bandstand (ch3-start).
- 6 new grey-picture boards (difficulty 3-5): Lucky Garden (Clover), Skate Pond (Skate), Echo Tunnel (Coco), Prism Fountain (Prism), Park Swings (Linky), Old Bandstand (Blaze) (ch3-board-N, ch3-fail-N). Map has 3 tabs. 18 of 30 members now join through the story; 12 stay visitor/practice members.
- Cliffhanger (ch3-done): a grey blob that looks like Plink drops its drum and runs away: "Wait... It looks like ME?!" -> "I want Chapter 4!" (ch4-want). Lore line in PLINK.md (look unchanged).
- Story stays free (Super Mario Run lesson, GAME_IP_STRATEGY #23); shop fake door is now "Chapter 4 Pass $2.99" (same event ids).
- record.js: `story 12..17` records Chapter 3. vr_collect.py pp list: ch3-start, ch3-board-1..6, ch3-fail-1..6, ch3-done, ch4-want.
Research: Super Mario Run (one $10 gate after 3 free stages: ~3.4% of 90M paid) -> GAME_IP_STRATEGY #23.
Tested (Playwright chromium, 390x844 + 1280x720): Ch1 board 1 cleared by bot on both sizes; greedy bot cleared all 6 Ch3 boards first try (390x844); home, Ch3 intro, Ch3 board, win card, chapter end, 3-tab map, shop screenshots; 0 console errors.
Data: newest play_data is still 12-23 (pre-story) - no leak to fix yet.
Next: read the story funnel when 12-24+ data lands (story-start -> tap1 -> ch1-board-1 -> ch1-done -> ret-d1) and fix the biggest leak; then M3 step 3: Plink outfits (soft currency) + a weekly chapter beat for clips.

## 2026-12-24 (late) - M3 step 3: Dress up Plink (outfits for paint stars)
Built:
- "Dress up Plink" screen from the Bandstand home (fit-open): Hat (Drum hat = canon default, Party hat 5, Flower crown 7, Crown 10), Cape (None, Red 6, Star 12), Baton (None, Gold 4, Rainbow 9). Paint stars only, never sold (fit-buy-hat/cape/baton). Big live preview, Plink reacts ("I look GREAT!").
- The chosen look shows everywhere Plink is drawn: home Bandstand, the game HUD during boards, practice room preview. Clips (record.js, fresh state) keep the canon look.
- Home button "Dress up Plink" says "NEW look to buy!" when you can afford one.
- Fake door "Outfit Pack $0.99 - coming soon" (fit-pack-want + buy-intent), honest "No payment is taken".
- vr_collect.py pp list: fit-open, fit-buy-hat, fit-buy-cape, fit-buy-baton, fit-pack-want.
Research: Pou (one blob you dress up, 500M Play installs by 2017; IAP criticism) -> GAME_IP_STRATEGY #25.
Tested (Playwright chromium, 390x844 + 1280x720): greedy bot cleared Ch1 board 1 (stars 3) on both sizes; dress screen buy/use all 3 slots, pack fake door, home with outfit, outfit Plink on a story board; save in localStorage; 0 console errors.
Data: newest play_data still 12-23 (no story events) - no leak to fix yet.
Next: read the story funnel when 12-24+ data lands and fix the biggest leak; then Chapter 4 (who is the grey look-alike?) or a weekly "Plink news" beat for clips.

## 2026-12-24 (late night) - M3 step 4: Chapter 4 "Sunny Harbor"
Built:
- Chapter 3 end now opens Chapter 4 ("Follow the grey blob!") instead of "Coming soon"; Story button "NEW! Follow the grey look-alike". Intro: foggy harbor, grey lighthouse, grey drum beats ringing from the stage (ch4-start).
- 6 new grey-picture boards (difficulty 4-5, hardest last): Lighthouse (Zoom), Boat Dock (Bibi), Candy Stand (Grabby), Fish Tank (Crystal), Fireworks Boat (Boomer), Drum Stage (Patch) (ch4-board-N, ch4-fail-N). Map has 4 tabs. 24 of 30 members now join through the story.
- Cliffhanger (ch4-done): the grey look-alike sits alone on the drum stage, says "...Plink?" and fades into fog; Plink: "It knows my NAME?!" -> "I want Chapter 5!" (ch5-want). Shop fake door is now "Chapter 5 Pass $2.99" (same event ids). Story stays free.
- record.js: `story 18..23` records Chapter 4. vr_collect.py pp list: ch4-start, ch4-board-1..6, ch4-fail-1..6, ch4-done, ch5-want.
Research: MAG Interactive talk (Homescapes/Merge Mansion/Lily's Garden): story = ad hooks + reason to wait for the next update; cliffhanger right after the hardest task -> GAME_IP_STRATEGY #28.
Tested (Playwright chromium, 390x844 + 1280x720): Ch1 board 1 cleared by bot on both sizes; greedy bot cleared all 6 Ch4 boards first try (390x844); home, Ch4 intro, 4-tab map, Ch4 board, Ch3 end, Ch4 end, done map screenshots; 0 console errors.
Data: newest play_data is still 12-23 (pre-story) - no leak to fix yet.
Next: read the story funnel when 12-24+ data lands (story-start -> tap1 -> ch1-board-1 -> ch1-done -> ret-d1) and fix the biggest leak first; content is now ahead of players (4 chapters), so the next runs should favour onboarding/leak fixes and a weekly "Plink news" beat over Chapter 5.

## 2026-12-24 (night 2) - M3 step 5: "Plink's Notes" (daily story beat, D1 hook)
Built:
- New Bandstand button "Plink's Notes N/14" right under Story: after Ch1 board 1, Plink leaves ONE new clue note per visit day (not a clock gate like 3 AM chats; missed days are never lost; never sold). Each note = Plink diary line (A1-A2) + drawn clue (grey footprints, sad drum, grey baton with the same star, old photo of two blobs, grey look-alike, door note, warm grey star). Note screen ends "Come back tomorrow for note N+1!".
- Hooks to the note: home button "NEW! Plink left you a note", daily-streak card "Plink left you a new note!", chapter map button "Plink left you note N!".
- Tracking: notes-open, note-1..14 (first read of each). Added to vr_collect.py pp list. All old events kept.
Research: Mystic Messenger (Cheritz 2016, real-time character chats -> daily habit, ~513k reviews 4.6; paid unlock of missed chats + rigid 1-5 AM times = friction) -> GAME_IP_STRATEGY #31.
Tested (Playwright chromium, 390x844 + 1280x720): fresh intro; bot cleared Ch1 board 1 on both sizes; home with NEW note, note 1, list, 13 simulated days -> 14/14 notes; screenshots of note screens; 0 console errors.
Data: newest play_data still 12-23 (pre-story build: new 7, ret-d1 1) - no story leak to read yet.
Next: read story funnel + note-N when 12-24+ data lands and fix the biggest leak; home screen is crowded - consider hiding old sticker hub below the fold for story players.

## 2026-12-24 (19:41 run) - First-session funnel polish (content is ahead of players)
Built (no new chapter on purpose: 4 chapters exist, ~5 players):
- Win card: the big green button is now "Next: <board> / Help <member>!" (starts the next board at once); "Map" is a small ghost button (was: "Back to map" first, Next second). Tracking win-next / win-map.
- Chapter map: new top button "Play: <next board> / Help <member>!" (map-play); "Plink left you note N" moves under it (blue) so the note never pulls a new player out of the story.
- Home: Story button subtitle says what is next ("Next: Flower Shop · help Petal!"); "Dress up" + "Bandstand" now share one row (home is shorter).
- Grey pictures are greyer (grey mix 0.5 -> 0.6) so "Pop the grey!" matches what you see and the repaint pops more in clips; colours still readable.
- Generic data-t click tracking. vr_collect.py pp list: win-next, win-map, map-play. All old events kept.
Research: Crossy Road (cosmetic characters, also earnable, opt-in ads; $10M / 50M downloads in ~3 months, $3M ads) -> GAME_IP_STRATEGY #34.
Tested (Playwright chromium, 390x844 + 1280x720): bot cleared Ch1 board 1 on both sizes (real taps on the canvas); win card -> Next starts board 2; map -> Play -> board intro -> board 2; home screenshots; 0 console errors.
Data: newest play_data still 12-23 (pre-story) - no leak to read yet.
Next: read win-next vs win-map and ch1-board-1 -> ch1-board-2 when 12-25+ data lands; fix the biggest leak first. Then: one opt-in "watch an ad for stars" hook (fake door, Crossy Road lesson) instead of more chapters.

## 2026-12-24 (21:41 run) - Rewarded-ad fake door (Crossy Road / Netmarble lesson, no real ads)
Built:
- Story fail card: new top button "Watch a short ad: +1 slot / Keep this board and go on!" (once per board, not after quitting). Tap = honest: Plink says "Ads are not on yet. This one is free!" and the board goes on with +1 slot (same as the coin revive, free).
- Story win card (first clear only): small dashed button "Watch a short ad: x2 stars / +3 more paint stars". Tap = +3 stars free, button says "Thank you! Ads are not on yet. So the +3 stars are free today!".
- No ad is shown, no SDK, nothing paid; never during story scenes.
- Tracking: ad-offer-revive, ad-want-revive, ad-offer-stars, ad-want-stars, ad-want (UNIT_ECONOMICS ad-want-<place>). Added to vr_collect.py pp list. All old events kept.
Research: Netmarble x AdMob rewarded video (opt-in users 3x retention, correlation; placements moved by feedback) -> GAME_IP_STRATEGY #37.
Tested (Playwright chromium, 390x844 + 1280x720): bot cleared Ch1 board 1 on both sizes; x2 stars button 3 -> 6 stars; forced story loss shows the ad revive, tap -> board continues (L.done false), no second offer after revive; 0 console errors.
Data: newest play_data still 12-23 (pre-story) - no leak to read yet.
Next: when 12-25+ data lands read story funnel + ad-want rate per place (ad-want / ad-offer); fix the biggest leak first. No new chapters until players catch up.

## 2026-12-24 (22:41 run) - Bandstand Visitors + Photo album (Neko Atsume lesson, D1 hook)
Built (no new chapter on purpose: content is ahead of players):
- After Ch1 board 1, ONE parade member visits Plink's Bandstand each day and stands next to Plink with a camera bubble. Tap the visitor (or the white "Visitor: <name> is here! / Tap to take a photo" button under the Bandstand) -> polaroid "New photo!" with the member's line, +1 paint star for a new photo.
- Each visitor loves one thing: Bun any day, Petal Bunting flags, Scoop Sky roof, Finn Lanterns, Dot Rainbow flags, Tock Star lights, Nickel Gold roof, Chili Red cape, Gusty Party hat, Mags Gold baton; 2 secrets (Goldie: Gold roof + Crown; Prism: Rainbow flags + Rainbow baton). Newest un-photographed match comes first; only members you have. Gives decor/outfits a reason and secrets to share tips about. Never sold.
- Photo album 12 (from the photo screen and "Visitors love decor!" on the Decorate screen): photos, "???" with the hint, "Secret!" for the 2 secrets; hint line "Who loves <thing>? Try it and see!".
- Tracking: visit-photo, visit-tap, photo-new, photo-1..12, photos-open (vr_collect.py pp list). All old events kept.
Research: Neko Atsume details (item-specific rare cats, tip trading, 10M by Dec 2015) -> GAME_IP_STRATEGY #39.
Tested (Playwright chromium, 390x844 + 1280x720): greedy bot with real taps cleared Ch1 board 1 on both sizes; home visitor button, photo, album, next-day Petal via Bunting (canvas tap), secret Goldie via Gold roof + Crown, decorate screen; record.js story clip run 0 errors; 0 console errors.
Data: newest play_data still 12-23 (pre-story: new 7, ret-d1 1) - no leak to read yet.
Next: when 12-25+ data lands read story funnel (story-start -> tap1 -> ch1-board-1 -> ch1-done -> ret-d1) + visit-photo on day 2; fix the biggest leak first.

## 2026-12-24 (23:41 run) - Winter event "Snow Day Parade" (Dec 24 - Jan 7), Snow hat
Built (no new chapter on purpose: content is ahead of players; a dated event gives lapsed players and clips a timely reason):
- Home button "Snow Day Parade!" (light blue, after Ch1 board 1, only until 2027-01-07, shows days left / progress) -> event map: Plink in a Snow hat with falling snow, 3 snow boards (Snowman/Dice, Ice Rink/Revvy, Winter Tree/Penny). Residents are 3 members no chapter gives, so the event is the fast way to get them.
- Finish all 3 -> "Snow Day is bright again!" scene: Dice, Revvy and Penny join, free event-only Snow hat (auto-equipped, stays forever, never sold), mystery tie-in "small grey footprints in the snow... like Plink's feet".
- Snow falls on the Bandstand during the event. Dress up: Snow hat in the Hat row ("Snow event" label; hidden after the event if not earned).
- Event boards reuse story mode (chap index 9, CHX()); win card "Next" now uses chapter length (works for 3-board event).
- Tracking: ev-open, ev-play, snow-board-1..3, snow-fail-1..3, snow-done, snow-hat (vr_collect.py pp list). All old events kept.
Research: Pokémon GO Winter Holiday 2026 (6.5-day event, free + $4.99 deluxe pass track, limited costumes) -> GAME_IP_STRATEGY #41.
Tested (Playwright chromium, 390x844 + 1280x720): greedy bot cleared Ch1 board 1 and all 3 snow boards on both sizes; screenshots home (snow + event button), event map, board intro, snow board, win card, event end, home with Snow hat, dress up; 0 console errors.
Data: play_data 12-24 still pre-story (new 7, ret-d1 1, no story events yet) - no leak to read.
Next: read story funnel + ev-open/snow-done when 12-25+ data lands; fix the biggest leak first. Event ends 01-07: after that the button hides automatically.

## 2026-12-25 (00:41 run) - Clip viewers land on Plink's "Hi! You saw me in a video!" + search (SEO) fix
Data first: play_data is CUMULATIVE. pp 12-22 = 12-23 = 12-24 (new 7, instant 7, run-normal 8, ret-d1 1). So 0 new players since the story build: nobody has seen Plink's story yet. The biggest leak is BEFORE the game (views -> visits), not inside it. No new content this run on purpose.
Built:
- Players who arrive with a clip source (?s=tt/ig/yt/th/bs/sv/x/fb/pin) skip the "Hue Town" page and are greeted by Plink: "Hi! You saw me in a video! / Yes, it's me, Plink! ... Now YOU can help me paint Hue Town!" -> "Let's parade!" -> board 1 (one tap). Source is saved (S.src). Tracking: clip-hello (vr_collect.py pp list). Others still see the 2-page intro. All old events kept.
- Search fix for the end card "search: paint parade game": og:description tells the story, og:url, canonical, keywords, JSON-LD VideoGame ("Plink! Paint Parade", alternateName "Paint Parade game", free), noscript h1 "Plink! Paint Parade - free paint parade game". <title> unchanged.
Research: Suika Game (strangers streaming it -> daily downloads x50,000, 4M by Nov 2023) -> GAME_IP_STRATEGY #44.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=tt shows the greeting, no source shows the old intro; real-tap greedy bot cleared Ch1 board 1 from the greeting on both sizes; 0 console errors.
Next: still blocked on traffic. Owner: CrazyGames upload + game link in TikTok/Instagram bio. Next build idea from #44: a small "creator kit" page (free link, no sign-up, short fail moments) for small streamers/VTubers - only after bio link is live. Read clip-hello / src-* when 12-25+ data lands.

## 2026-12-25 (01:41 run) - "Invite a friend" (word of mouth; Among Us lesson)
Data first: play_data 12-24 unchanged (pp new 7, ret-d1 1, no story events) - still 0 new players since the story build. Leak = before the game. So this run adds a player-brings-player loop, not content.
Built:
- Home button "Invite a friend" (pink, after Ch1 board 1; shows "Friends who came: N") -> invite screen: Plink "More painters, please!", rewards listed (+5 paint stars per friend who comes, Friend cape for Plink with the first friend, +3 stars for the friend), the message with a personal link ?s=fr&r=<6-char id>, "Send to a friend" (native share sheet, else copy).
- Friend arrival (?s=fr&r=..): skips to Plink "Hi! Your friend sent you!" + 3 paint stars -> board 1 in one tap; counts +1 on public counter pp.v1.ref.<id> (no account, no personal data).
- Inviter: home checks that counter (max every 10 min, only after sending once) and gives +5 stars per new friend + "Friend cape" (pink with white hearts, cape row in Dress up, label "Invite a friend", never sold).
- Tracking: fr-hello, src-fr, invite-open, invite-send, invite-shared, invite-copy, fr-reward, fr-cape (vr_collect.py pp list). All old events kept.
Research: Among Us (friends + streamers -> 70M downloads Oct 2020, then -90% because the game stopped moving) -> GAME_IP_STRATEGY #46.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=fr&r=abc123 shows the friend greeting (+3 stars); real-tap greedy bot cleared Ch1 board 1 on both sizes; home invite button, invite screen, send, simulated friend count -> +5 stars + Friend cape, dress up with Friend cape on, plain visit still shows old intro; 0 console errors. Counter read (abacus /get from the browser) not testable here (sandbox blocks the host) - fails silently if blocked.
Next: read invite-open / invite-send / src-fr / fr-reward when 12-25+ data lands; if invite-send>0 but fr-reward=0 check the abacus /get CORS on the live site. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (02:41 run) - Home v2: one big Story button + a 3x3 tile grid (Capybara Go lesson: simple on top)
Data first: play_data 12-24 unchanged (pp new 7, ret-d1 1, no story events) - still 0 new players since the story build; leak = before the game. No new content on purpose.
Problem: after 9 builds the Bandstand home had ~10 tall stacked buttons (1,290 px at 390x844): Notes, Snow, Invite, Members, Shop, Dress up, Decorate, Practice, Daily all looked equally loud below Story.
Built:
- Home v2: Bandstand -> visitor -> big green Story button (unchanged text) -> a 3-column tile grid: Snow Day (event only), Notes, Members, Dress up, Bandstand, Invite (after board 1), Practice, Daily, Shop. Everything fits on the first screen on 390x844 and 1280x720 (page 1,293 -> 1,136 px; the grid ends at ~620 px).
- Red "NEW" badges on tiles, max 2 at a time in priority order (Snow, Notes, Dress up, Bandstand, Daily) so the eye goes to 1-2 things, not 5.
- Same actions (data-a) as before; tracking added: home-story, home-tile-event/notes/members/fit/deco/invite/practice/daily/shop (vr_collect.py pp list). All old events kept. build_portal.py updated (Invite tile hidden in the portal copy; build ok).
Research: Capybara Go (Habby; $100M player spending in ~3 months, peak $33.3M/month Dec 2024; "streamlined gameplay on the surface, retention and monetization underneath") -> GAME_IP_STRATEGY #49.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=tt greeting -> "Let's parade!" starts story; greedy bot cleared Ch1 board 1 on both sizes (ch1=1); every tile opens its screen (event map, note, members, dress up, decorate, invite, endless run, daily run, shop) and Story opens the map; 0 console errors.
Next: read home-tile-* when data lands: which tile gets the first tap after board 1 tells which system players want (members vs dress up vs notes). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (03:41 run) - "Share it: before / after" picture on every story win (Wordle lesson)
Data first: play_data 12-24 unchanged (pp new 7, ret-d1 1, no story events) - still 0 new players since the story build; leak = before the game. So this run adds one more player-brings-player loop, no new content.
Built:
- Story win card: Map + blue "Share it / before / after" side by side (last board of a chapter: small share button under Next). Makes a 1080x1350 picture: "Plink! Paint Parade", board name, grey BEFORE (with grey footprints) -> colour AFTER, "I painted it back! <member> joined my parade!", the member, Plink, "Can you help Plink too?" + link. Native share sheet with text + ?s=pic link; else "Save the picture" button.
- Arrival ?s=pic: Plink "Hi! Your friend painted a picture! ... Now it's YOUR turn!" -> board 1 in one tap.
- Tracking: pic-share, pic-shared, pic-save, pic-hello, src-pic (vr_collect.py pp list). All old events kept.
Research: Wordle (90 players -> ~300k in ~2 months after the emoji share grid) -> GAME_IP_STRATEGY #51.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=pic / ?s=tt / plain intros correct; greedy bot cleared Ch1 board 1 on both sizes (ch1=1); Share it -> save link + card image looked at (clean); 0 console errors.
Next: read pic-share / src-pic / invite-send / home-tile-* when 12-25+ data lands; fix the biggest funnel leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (04:41 run) - Poke Plink: squish -> giggle -> daily "Tickle star" (Talking Tom lesson)
Data first: play_data 12-24 unchanged (pp new 7, ret-d1 1, no story events) - still 0 new players since the story build; leak = before the game. So only a small character-love step this run.
Built: tapping Plink on the Bandstand now escalates with fast taps: 1-3 = wobble squish + "Boing!/Squish!", 4-6 = closed happy eyes ^ ^ + "Hee hee! That tickles!", 7 = big hop + "Tickle star! +1" (+1 paint star, once a day; later 7-streaks just laugh). Players who never poked see "Psst... tap me! Hee hee!". Tracking (once per day each): plink-poke, plink-tickle (vr_collect.py pp list). All old events kept.
Research: Talking Tom (poke-the-character toy -> 10B+ downloads, 40B video views) -> GAME_IP_STRATEGY #54.
Tested (Playwright chromium via local http, 390x844 + 1280x720): greedy bot cleared Ch1 board 1 on both sizes; home -> 5 taps giggle face, 7 taps +1 star (3->4), 7 more taps no extra star; 0 console errors; screenshots looked at.
Next: read plink-poke / home-tile-* / pic-share when data lands. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (05:41 run) - Plink face first: new link preview + app icons (Korean SNS-character lesson)
Data first: play_data 12-24 unchanged (pp new 7, ret-d1 1, no story events); no 12-25 file yet. Leak = before the game, so this run fixes what a stranger sees BEFORE tapping.
Problem: og.png (link preview for the bio link, Invite a friend and ?s=pic shares) was still the pre-rebuild picture: "Paint Parade / Tap. Pop. Combo." + a grey board, no Plink. Icons were an old blue ball.
Built: og.png 1200x630 drawn with the game's own Plink/picture/member code: "Plink! Paint Parade", "Hue Town went grey. Help Plink paint it back!", grey BEFORE -> colour AFTER, Plink big + 3 members. Icons 180/192/512 = Plink face. og:image ?v=2 + width/height/alt + twitter:image; manifest name "Plink! Paint Parade", short "Plink". build_portal.py updated (strips twitter:image and the new apple-touch tag; build ok). No game logic changed; all tracking unchanged.
Research: KOCCA white paper (Dec 2026) on SNS characters (Ganadi, Nurungjwi, Chill Guy): one shared drawing builds recognition; 69% buy for the look; meme interest fades in 1-2 weeks -> GAME_IP_STRATEGY #57.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=tt greeting ok; bot cleared Ch1 board 1 on both sizes; 0 console errors; og.png and icons looked at.
Next: Plink feelings stickers/reactions (reusable daily emotions) as a share item; read 12-25 data when it lands. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (06:41 run) - Plink stickers: 6 feelings you can send (LINE stickers lesson)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game, so one more player-brings-player item that is pure character.
Built:
- plinkDraw now takes a face (hi, yay, thx, love, wow, night): new Plink expressions (big grin, ^ ^ + blush, heart eyes, O mouth, sleeping + zZ). Plink wears the player's Dress up outfit on stickers.
- Home tile "Stickers N/6" (NEW badge when a sticker unlocks; a lone last tile now spans the row, so Shop no longer sits alone in a corner) -> "Plink stickers" screen: big preview, 3x2 grid, Hi! + Yay! free, Thank you!/Love it!/Wow!/Good night! unlock at Ch1 boards 1-4 ("Paint board N" on locked ones = reason to play). "Send this sticker" -> 720x720 PNG + text + ?s=stk link (native share, else "Save the sticker").
- Arrival ?s=stk: Plink "Hi! Your friend sent you my sticker!" -> board 1 in one tap.
- Tracking: stk-open, stk-send, stk-shared, stk-save, stk-hello, src-stk, home-tile-stk, stk-face-<key> (vr_collect.py pp list). All old events kept.
Research: LINE stickers -> LINE Friends ($270M+/year stickers by 2016) -> GAME_IP_STRATEGY #60.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=stk greeting; bot cleared Ch1 board 1 on both sizes; home tile, sticker screen (3 locked after board 1), all-unlocked screen, send -> save link, 720 card looked at; 0 console errors.
Next: read stk-send / pic-share / invite-send / home-tile-* when 12-25+ data lands; fix the biggest funnel leak first. Later: paid sticker pack per chapter (demand event only until owner says go). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (07:41 run) - Chapter 5 "Misty Hills" (story progress; Hello Kitty Island Adventure lesson)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game (owner levers). The last 7 runs added share loops; this run moves Plink's STORY forward instead (the owner's revenue base + new cliffhanger beat for clips).
Built:
- Chapter 4 end now opens Chapter 5 ("Chapter 5 is open: Misty Hills!", yellow "Follow it into the fog!"). Old ch5-want fake door replaced; demand moves to "I want Chapter 6!" (ch6-want).
- ch5Intro: grey misty hills, grey footprints up to a grey stage; Plink "The fog took the grey blob up here. It knows my name. I must know why!".
- 6 boards (12x12 pictures, difficulty 4,4,5,5,5,5): Fog Road/Zip, Windmill/Stack, Book Tree/Sage (the last 3 members no chapter gave), Moon Pond/Finn, Music Box/Tock, First Stage/Dot (old friends come back; owned ones give shards).
- chapter5End: on the first parade stage the grey look-alike puts down a tiny grey hat like Plink's, says "You forgot me." and walks into the hills; Plink "My old hat?! Who ARE you?!"; "Chapter 6: Coming soon" + I want Chapter 6!.
- Map tabs show "Ch. 1..5" when there are 5 chapters; home Story button covers Ch5 / "Chapter 6 coming soon"; offer "Chapter 6 Pass" (was Chapter 5 Pass; still a fake door, early access only - story is never sold); note 14 + notes screen no longer promise Chapter 5.
- Tracking: ch5-start, ch5-board-1..6, ch5-fail-1..6, ch5-done, ch6-want (vr_collect.py pp list). All old events kept.
Research: Hello Kitty Island Adventure (permanent story chapters + timed events, PC peak 8,393 CCU) -> GAME_IP_STRATEGY #63.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=tt greeting -> real-tap greedy bot cleared Ch1 board 1 on both sizes; with ch1-4 done: Ch4 end -> Ch5 intro -> map -> Fog Road intro -> bot cleared Ch5 board 1 (Zip joins) on both sizes; Ch5 end + I want Chapter 6; full Ch5 map; home; 0 console errors; screenshots looked at (tiny hat redrawn to read as a hat). Portal build ok.
Next: read 12-25+ data (story events, home-tile-*, share events) and fix the biggest leak; if still 0 new players, keep story/characters moving at low cost. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (08:41 run) - Cold open: new players land ON board 1 (0 taps before play)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game; inside the game the first leak is new -> tap1, so this run cuts the first-session "Flats" (GAME_IP_STRATEGY #64/#65/#66).
Built: first visit no longer shows 2 story pages (Next / Let's parade). coldStart() starts Ch1 board 1 at once: the Bakery picture is in full colour with "Hue Town loves colour!", then the colour drains to grey in a diagonal wave, grey footprints walk across, caption "Then the Grey came..." (3 s, never blocks taps); header Plink says "Hi! I'm Plink!" (or the ?s= greeting: video / friend +3 stars / picture / sticker), then "Help me paint it back!"; TAP ring as before. The old intro() stays for the Story button path. Tracking: new cold-start; story-start, instant and all hello events kept (vr_collect.py pp list).
Research: Microsoft Research "The First Hour Experience" (CHI PLAY 2014): deal-breakers + holdouts -> GAME_IP_STRATEGY #66.
Tested (Playwright chromium via local http, fresh storage, 390x844 + 1280x720 with ?s=tt): board 1 is live on load (overlay hidden), colour -> grey + caption + greeting looked at at 0.6 s / 1.8 s / 3.4 s; real-tap greedy bot cleared Ch1 board 1 on both sizes ("Bun joins the parade!"); 0 console errors.
Next: judge cold-start -> tap1 -> board-1 when new players arrive; fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (10:41 run) - "Keep my parade": save link so progress is never lost (customer value: trust/staying)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game (owner levers).
Why: our players come from TikTok/Instagram clips = in-app browsers with their own storage; mobile browsers also clear localStorage. A player who opens the game later in Safari/Chrome lost every member, star and chapter -> the bond with Plink is gone (GAME_IP_STRATEGY #69).
Built: Settings "Keep my parade (save link)" -> screen with Plink ("Keep me safe!" / "Take me with you!") + a lock, boards/members/stars, the save link (#save-<base64url of the save>), "Save my link" (native share, else copy). One-time nudge on the Bandstand for in-app browser players after Ch1 board 1 (never in #rec). Opening a save link: "Your parade is here!" with the numbers, warns if this browser already has a parade, Load / Keep this one; hash removed after; Plink "I came with you! Hee hee!". Broken link -> friendly message.
Tracking: keep-open, keep-nudge, keep-copy, keep-shared, keep-load-open, keep-load, keep-bad (vr_collect.py pp list). All old events kept.
Tested (Playwright chromium via local http, Instagram UA, 390x844 + 1280x720): ?s=tt cold start -> real-tap greedy bot cleared Ch1 board 1 ("Bun joins the parade!") on both sizes; home -> daily -> nudge once, second home no nudge; settings button; save link loaded in a fresh browser (ch1=1, hash cleared); bad link message; 0 console errors; screenshots looked at.
Next: read keep-* and story events when 12-25+ data lands; fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (11:41 run) - "Plink helps: easy try" after 2 fails (customer value: no one gets stuck; Candy-Crush-like personalized difficulty lesson)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game (owner levers); inside, a stuck board is where a new fan quits.
Built: each story board counts fails (save key fl, cleared on win). From the 2nd fail on the same board the fail card shows Plink "This one is hard! Let me help you." + big green "Plink helps: easy try" (2 more slots, same picture, same friend; Try again becomes the outline button). Starting it: Plink "I help you! 2 more slots!". Free, no mark on the save, never sold. Works in every chapter + Snow Day.
Tracking: help-offer, help-on, help-win (vr_collect.py pp list). All old events kept.
Research: Netzer/Ascarza/Runge field test (300k players: easier boards for at-risk players = +1 play day/month, ads +21%, IAP up to +79%) -> GAME_IP_STRATEGY.
Tested (Playwright chromium via local http, 390x844 + 1280x720, ?s=tt fresh storage): real-tap greedy bot cleared Ch1 board 1 on both sizes; 2 fails on Clock Tower -> help card; easy try = 7 slots (was 5) -> bot cleared it, fail count cleared; 0 console errors; screenshots looked at.
Next: read help-* / story events when data lands; fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (12:41 run) - "Plink learns your name" (customer value: connection - the character remembers you)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game (owner levers).
Built: after Ch1 board 1, the next Bandstand visit asks once (never before play, never in #rec): "Plink wants to know you!" + "What is your name? I want to say it at every parade!", name box (12 letters, letters/numbers only, kept only on this phone), live "Hi, Mia!", "That's me!" / "Not now". Then Plink greets by name on home (once per session), cheers on board wins ("Thank you, Mia!"), and the before/after share card says "Mia painted it back! / Bun joined Mia's parade!" (long names shrink). Settings: "Tell Plink your name" / "My name: Mia". Name rides in the save link. __g() also exposes PLH, settings, picCard (tests).
Tracking: name-ask, name-edit, name-set, name-change, name-skip (vr_collect.py pp list). All old events kept.
Research: Bside AI companion (D1 ~60% self-reported; doing > chatting) -> GAME_IP_STRATEGY #74.
Tested (Playwright chromium via local http, fresh storage, ?s=tt, 390x844 + 1280x720): real-tap greedy bot cleared Ch1 board 1 on both sizes; daily -> name ask; empty -> "Type your name first!"; "Mia<b>" -> "Miab" (sanitised); Enter saves -> home "Hi, Miab! Yay!"; reload -> greeting by name; settings button; 12-letter name fits the share card; 0 console errors; screenshots looked at.
Next: read name-set vs name-skip + ret-d1 when data lands; fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (13:41 run) - "Story so far": recap card for returning players (customer value: staying; MAG Develop 2023 recap lesson)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game (owner levers); for the few who come back, a new day should pull them straight back into Plink's story.
Built: on the first Bandstand visit of a new day (after the streak card, after name/keep prompts, never in #rec, once per session) a player with Ch1 board 1 done sees "Story so far": Plink + the last cliffhanger in one line (per chapters done: Grey took the colour / grey footprints / grey baton / look-alike ran / "...Plink?" / tiny hat "You forgot me."), "Then you painted the X. Y joined us!", "Let's go on, <name>!", chapter + N/6, one big button: "Continue: <next board>" straight into the board (or "Continue the story" -> chapter intro, or "See the map / Chapter 6 is coming soon!"), "Later" -> home.
Tracking: recap-show, recap-go, recap-skip (vr_collect.py pp list). All old events kept.
Research: MAG Interactive talk (Develop 2023): "Recap what's happened and give players reminders to keep them on track" -> added to GAME_IP_STRATEGY #28.
Tested (Playwright chromium via local http, 390x844 + 1280x720): ?s=tt cold start -> real-tap greedy bot cleared Ch1 board 1 on both sizes; next-day mid-Ch1 recap -> Continue started story board 3 (index 2); Ch2-start and all-done recaps; Later -> home with no repeat; same-day reload no recap; 0 console errors; screenshots looked at.
Next: read recap-go vs recap-skip + ret-d1 when data lands; fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (15:41 run) - "You choose Plink's story!": Chapter 6 fan vote (customer value: staying + community moment; Splatfest lesson)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game (owner levers). A vote is a reason to come FOR Plink from a clip ("You decide what Plink does next - vote in the game").
Built: vote6 screen: Plink + grey blob with the tiny hat, "The grey blob has a tiny hat like mine. What do I do in Chapter 6? You pick! The most votes win." 3 choices: Follow the grey blob / Ask all friends to help / Paint the tiny hat. One vote per phone, free. Results screen: your pick starred + bars from the live counters (abacus /get, 3.5 s timeout; offline/localhost -> only your vote), "N fans voted so far", "Ask a friend to vote" (-> Invite). Entry points: dashed Bandstand banner "Vote: Plink's Chapter 6!" (after Ch1 board 1, until you vote, hidden on visitor days), Chapter 5 end button "You choose: what does Plink do next?", clip link ?s=vote: cold start says "Hi! Paint one, then vote!" and the first Bandstand visit after board 1 opens the vote. Chapter 6 must follow the winning choice (logged here as a promise to fans).
Fix: coldStart timers crashed (RUN null) if the player left board 1 within 3 s.
Tracking: vote-open, vote-hello, vote-cast, vote6-follow/friends/hat, vote-res, vote-later, vote-ch5end, vote-invite, home-tile-vote, src-vote (vr_collect.py pp list). All old events kept.
Research: Splatoon final Splatfest (Marie won, July 2016) written into Splatoon 2's prologue; Silent Hill: Ascension daily audience votes -> GAME_IP_STRATEGY #78.
Tested (Playwright chromium via local http, fresh storage, ?s=vote, 390x844 + 1280x720): real-tap greedy bot cleared Ch1 board 1 on both sizes; daily card -> vote opens; pick -> results (1 vote, starred); next home no repeat (name ask next); banner on home; Ch5 end -> vote; 0 console errors; screenshots looked at.
Next: read vote6-* + src-vote when data lands; Chapter 6 built on the winning choice; fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (16:41 run) - Chapter 1 VICTORY PARADE (customer value: the emotional payoff; the title promise "Paint Parade" finally shown)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events). Leak = before the game (owner levers).
QA first (new marketing/qa_journey.js, real taps, follows the main button on every card): fresh ?s=tt player went board 1 -> Ch1 done -> Ch2 intro -> Ch2 board 5 with no dead end, 0 console errors; Bandstand path (Map -> streak -> name ask -> home -> decorate) fine. Finding: Ch1 end was a STATIC row of 6 pictures - finishing the chapter never showed a parade, though the game is "Paint Parade" and Plink is the drum major.
Built: chapterEnd() canvas is now a looping parade: bunting over repainted Hue Town, Plink leads the 6 members you won (Bun, Petal, Scoop, Finn, Dot, Tock) marching across, bobbing, music notes, confetti, a short drum march (sound setting respected); tap the scene = everyone hops + cheer note; Plink line "Look! It's OUR parade! Thank you, <name>!"; "Your parade: Bun, Petal, ..." line. Reduce motion = still line-up, no confetti. Buttons unchanged (Follow the footprints! / Later).
Tracking: parade-tap (vr_collect.py pp list). All old events kept (ch1-done unchanged).
Research: send-off/victory-parade endings (Persona 5 Royal, Kirby's Adventure, Anticipation Parade) -> GAME_IP_STRATEGY #81.
Tested (Playwright chromium via local http, 390x844 + 1280x720): real-tap greedy bot cleared Ch1 board 1 on both sizes; parade screenshots at 1.5/4/7 s, tap, reduced motion looked at; Follow the footprints! -> Market Street intro; 0 console errors.
Next: same parade payoff for Ch2-5 ends (each with that chapter's members) if parade-tap shows people touch it; read 12-25+ data and fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-25 (17:41 run) - The parade GROWS: Ch2-5 ends open with every member you won (customer value: collection you can see + feel; Pikmin Bloom squad lesson)
Data first: no 12-25 play_data yet; pp 12-24 unchanged (new 7, ret-d1 1, no story events; the collector file still has no tap1/board-1 keys). Abacus is not reachable from this cloud session. Leak = before the game (owner levers).
Built: chapter ends 2-5 got a new first beat, paradeEnd(c): the same victory parade as Ch1 but with ALL members won so far (Ch2 end 12 + Plink = "13 long", Ch3 19, Ch4 25, Ch5 28), smaller and faster when the line is long, that chapter's 6 repainted pictures on top, bunting, confetti, drum march, tap = all hop; Plink "Our parade is N long now! Thank you, <name>!", "With us: <this chapter's members>", main button "Wait... what is that?" -> the old cliffhanger scene (grey baton / look-alike / "...Plink?" / tiny hat + vote), or Back to the Bandstand. Ch1 end now uses the same shared paradeDraw() (unchanged look). chX-done is tracked once (at the parade beat).
Tracking: parade-2..5, parade-tap-2..5, pnext-2..5 (vr_collect.py pp list). All old events kept (ch2..5-done, parade-tap).
Research: Pikmin Bloom (collected characters "follow you wherever you go"; speed-ups sold, not characters) -> GAME_IP_STRATEGY #83.
Tested (Playwright chromium via local http, 390x844 + 1280x720): qa_journey real-tap greedy bot cleared Ch1 boards 1-2 from ?s=tt cold start on both sizes; all 4 parade beats + tap + "Wait... what is that?" -> Ch5 cliffhanger; reduced motion (still line-up); Ch1 parade still fine; 0 console errors; screenshots looked at.
Next: Chapter 6 on the winning vote when votes arrive; read parade-N / pnext-N; fix the biggest leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-26 (05:41 run) - First tap can't miss + no-tap tracking + reliable tracking (customer value: the first minute)
Data first (12-25 file, cumulative deltas vs 12-24): new +2 (src-th +2, clip-hello +2), instant +2, story-start +3, cold-start +1, run-story +1, tap1 0 (still 0 ever since tap1 went live 12-24). Biggest leak = new -> tap1 (0/2). Also instant +2 but cold-start +1: a cold start fired ~8 hits in the same millisecond and some were lost.
Built: (1) tracking queue: hits go out one by one 260 ms apart, flushed on page hide (tested: new, src-th, day, instant, story-start, cold-start, clip-hello, run-story all arrive in order). (2) a tap near the blobs that hits no column sends from the nearest column (fat finger / gap) - the first tap always does something. (3) no tap after 7 s on the cold start -> Plink "Tap the big blob! Down there!" + the tutorial ring restarts. (4) the TAP! arrow no longer covers the "Tap a blob to send it" text (text moved right on step 0).
Tracking: notap-7s, left-notap (page hidden before any tap, once), tap-near (once) (vr_collect.py pp list). All old events kept.
Research: Poki "Easy access" guide (skip screens, safe first level, gestures not text, loading drop-off) -> GAME_IP_STRATEGY #86.
Tested (Playwright chromium via local http + a fake-host route to watch the abacus hits, iPhone 13 / 390x844 + 1280x720): gap tap -> blob sent; no tap 7 s -> Plink line + notap-7s; qa_journey real-tap greedy bot cleared Ch1 boards 1-4 (390) and board 1 (1280) from ?s=tt cold start; 0 console errors; screenshots looked at.
Next: read tap1 / notap-7s / left-notap. If people leave before any tap even with Plink asking, the problem is before the board (load time in the in-app browser, or the clip promise vs. what they see) -> test a 1-s "Plink waves + big TAP" first frame. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-26 (16:41 run) - Big Plink guides the first tap (customer value: first minute; people come from a Plink video and should SEE Plink)
Data first: no 12-26 play_data yet; pp 12-25 cumulative: new 9, story-start 3, run-story 1, tap1 0 (never fired since 12-24). Biggest leak = new -> tap1. Finding from first-frame screenshots: the guidance was a ring + "TAP!" + a text bar; Plink himself was only a 15px icon at the top, far from the blob.
Built: on the first board (tutorial step 0, until the first tap) a big Plink (R 24) stands in the gap between the two blob columns, bobbing, with a waving arm and hand pointing at the ringed first blob. Tapping Plink also sends a blob (nearest-column tap from 05:41). He leaves at the first tap. No new screen, nothing to read.
Tracking: guide-plink (once, when shown) (vr_collect.py pp list). All old events kept.
Research: Roblox Creator Docs onboarding techniques (visual guides over text; "Players generally don't like to read instructions") -> GAME_IP_STRATEGY #88.
Tested (Playwright chromium via local http, ?s=tt cold start, 390x844 + 1280x720): first frame screenshots at 1.2/3/8 s looked at (Plink beside the ring, no overlap with TAP!/text bar); tap on Plink -> blob sent, tap1 set; qa_journey real-tap greedy bot cleared Ch1 board 1 on both sizes; 0 console errors.
Next: read guide-plink vs tap1 / left-notap when 12-26+ data lands. If tap1 stays 0 with Plink pointing, the leak is before the board (in-app load or clip promise). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-27 (05:41 run) - Plink keeps guiding after the first tap (customer value: first minute; leak tap1 -> board-1)
Data first (12-26 file vs 12-25): new 9->10, tap1 0->1 (FIRST ever), src-bs +1 (Bluesky post works), clip-hello +1, story-start +1. No ch1-board-1 and no ch1-fail-1: the one player who tapped left in the middle of board 1. Board 1 itself is short (bot: 7 taps, ~12 s; sloppy bot also wins). Finding from screenshots: after the first tap the board went silent - no ring, no Plink, no text - so a new player who stops has no "what now".
Built: on the first board, after the first tap, if there is no tap for 3.5 s (belt empty), Plink stands beside the next useful blob (slot first, else a column top whose colour still has pixels) with the pulsing ring + TAP! arrow, and says one line ("Again! Tap a blob!" / "More! Tap one more!" / "Keep going! Tap!"), once per pause. The old tutorial text bar hides when he comes, so TAP! never covers text.
Tracking: idle-b1 (once), b1-tap3 (3 taps on board 1, once), left-b1 (page hidden during board 1 after tap1, once) (vr_collect.py pp list). All old events kept.
Research: Nordcurrent 80.lv interview ("clear goals, quick wins", progressive disclosure) -> GAME_IP_STRATEGY #91.
Tested (Playwright chromium via local http, ?s=tt fresh storage, 390x844 + 1280x720): 1 tap then wait -> Plink + ring on the next blob at 3.5 s, line shown, no overlap; idle-b1 + b1-tap3 flags set; qa_journey real-tap greedy bot cleared Ch1 board 1 on both sizes; 0 console errors; screenshots looked at.
Next: read b1-tap3 / idle-b1 / left-b1 vs ch1-board-1. If players leave after 3+ taps, board 1 should end sooner (5 taps) or show progress ("2 more!"). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-27 (16:41 run) - "Painted N%" bar + Plink cheers at half / almost (customer value: first minute; leak tap1 -> board-1)
Data first: no 12-27 play_data yet; pp 12-26 unchanged since the 05:41 run (new 10, tap1 1, no ch1-board-1). Leak = the one player who tapped left mid board 1. Finding: a story board showed no progress at all (only "Bakery" + score), so a new player could not see how close the picture was.
Built: on every story board (grey picture) the Slots line now holds a rainbow "Painted N%" bar (smooth fill, Slots text moved left; endless keeps the old centred line). Plink cheers once at 50% ("Half done! Go go!") and once at 80% ("Almost! A little more!").
Tracking: b1-half, b1-almost (first board only, once) (vr_collect.py pp list). All old events kept.
Research: Stankovic "Density of goals" (ironSource LevelUp) -> GAME_IP_STRATEGY #93 (Columbia easier-boards study already #71).
Tested (Playwright chromium via local http, ?s=tt fresh storage, 390x844 + 1280x720): bar shows 46% / 67% mid board, no overlap with slots or TAP!; b1-half + b1-almost flags set; qa_journey real-tap greedy bot cleared Ch1 board 1 (and 2-3) on both sizes; 0 console errors; screenshots looked at.
Next: read b1-tap3 / b1-half / b1-almost / left-b1 vs ch1-board-1. If players still leave before half, make board 1 smaller (5 taps). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-28 (05:41 run) - Tap anywhere + tapping hand + Plink shows the first move (customer value: first minute; leak new -> tap1)
Data first (12-27 file vs 12-26): new 10->11, guide-plink 1, notap-7s 1, left-notap 1, tap1 unchanged (1 ever). The new player SAW big Plink pointing, waited past 7 s, and left with no tap. Pointing alone is not enough: the player may not know where to tap or what a tap does.
Built: (1) on the first board (tutorial step 0) ANY tap anywhere on the game screen sends the ringed blob (pause corner excluded); text 'Tap anywhere to send a blob', 7 s line 'Tap anywhere! Go!'. (2) a white tapping hand presses the ringed blob every 1.2 s with a ripple. (3) at 10.5 s with no tap, Plink sends the first blob himself ('Look! Like this!'), pixels pop and the picture starts to get colour, then 'Now you! Tap anywhere!'; the guide (ring, hand, big Plink) stays on the next blob; the demo's leftover never switches the tutorial to the slot text.
Tracking: tap-any (once), auto-demo, demo-tap1 (first tap after the demo) (vr_collect.py pp list). All old events kept.
Research: Supersonic FTUE ('visual cues like tap fingers', fun 'right up front', Trash Tycoon 60% tutorial churn) + GameDev.net hyper-casual analysis (Stack: 'start the game by tapping anywhere') -> GAME_IP_STRATEGY #96.
Tested (Playwright chromium via local http, ?s=tt fresh storage, 390x844 + 1280x720): hand at 3 s, demo at 10.5 s, 'Now you!' at 13 s, tap on the empty upper-right of the screen -> blob sent, tap1 + tap-any set; qa_journey real-tap greedy bot cleared Ch1 board 1 on both sizes; 0 console errors; screenshots looked at.
Next: read tap-any / auto-demo / demo-tap1 vs left-notap. If the demo still gets no tap, the problem is before the game (clip promise / in-app load) -> owner levers + test a clip that shows the exact first screen. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-28 (16:41 run) - Old phones saw a BLANK screen: canvas roundRect polyfill + crash tracking (customer value: first minute; leak new -> tap1)
Data first: no 12-28 play_data yet; pp 12-27 unchanged since the 05:41 run (new 11, tap1 1 ever, left-notap 1). Question asked this run: does the game even start for everyone who lands?
Finding: the game draws everything with canvas ctx.roundRect, which does not exist on iOS Safari < 16 or Chrome/Android WebView < 99 (older in-app browsers). Test with roundRect removed: "ctx.roundRect is not a function" on the first frame -> an empty beige screen, nothing to tap. Any such visitor counted as new/instant but could never reach tap1.
Built: a tiny roundRect polyfill (arcTo, for canvas and Path2D) in its own script before the game; only used when the browser lacks it. One global error listener.
Tracking: no-rrect (polyfill was needed = an old browser came), js-err (first JS error in the session), js-err-new (that error hit a player before any tap / Ch1 progress) (vr_collect.py pp list). All old events kept.
Research: Peridot (AR pet, no story, ~$2.9m lifetime IAP, servers off 2026-08-31) and Hello Kitty Island Adventure are already in GAME_IP_STRATEGY (#30, #9/#63/#90) - no new line.
Tested (Playwright chromium via local http, ?s=tt fresh storage): with roundRect deleted the first board now renders identically (screenshot looked at), 0 console errors; fake-host route showed no-rrect + js-err + js-err-new hits; qa_journey real-tap greedy bot cleared Ch1 board 1 at 390x844 (normal + old-browser mode) and boards 1-2 at 1280x720 (normal + old-browser mode); Bandstand + Decorate in old-browser mode fine.
Next: read no-rrect / js-err-new vs new. If js-err-new shows up, find which old API breaks next (no WebKit in this box - test by deleting APIs). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-29 (05:41 run) - Are the "players" real? Visible-time guide + preload/in-app diagnostics (customer value: first minute; leak new -> tap1)
Data first (12-28 file vs 12-27): new 11->13 (src-sv +2, src-ig +1), guide-plink +3, notap-7s +2, auto-demo +1, left-notap +1, tap1 0 (still 1 ever), no no-rrect / js-err. So nobody tapped even after Plink's demo, and nothing crashed. Before changing the board again, check whether these opens are people who SAW the game (link previews / in-app browsers preload pages hidden - GAME_IP_STRATEGY #100, same check the Ranta task added 12-29).
Built: (1) VT() = ms the page was really visible; the cold-start guide timers (hello 0.3 s, "Help me" 2.8 s, 7 s ask, 10.5 s demo) now count VISIBLE time, so a preload or background tab no longer burns the demo before a person looks (tested: opened hidden 12 s -> nothing; visible -> ask at +6 s, demo at +9.5 s). (2) first-visit diagnostics.
Tracking: open-hid (new player's page opened hidden), ua-bot (webdriver / bot / preview UA), iab-tt / iab-ig / iab-fb / iab-line (in-app browser), seen-new (visible >= 1 s), input-new (any touch/key/wheel anywhere), left-notap-v0/v3/v10/v30 (visible seconds before leaving with no tap) (vr_collect.py pp list). All old events kept.
Research: Pandoland (Game Freak/WonderPlanet mobile RPG, hundreds of collectible companions + crossovers, global May 2025, closed Mar 2026, 11 months) and Gudetama Tap (Sanrio idle tapper, 2018-2022) -> GAME_IP_STRATEGY #101.
Tested (Playwright chromium; localhost qa_journey + a fake-host route that captures the abacus hits): qa_journey real-tap greedy bot cleared Ch1 board 1 at 390x844 and 1280x720, 0 console errors; hidden-open test: hits in order, demo + tap1 after becoming visible; leave at 4.5 s -> left-notap + left-notap-v3; screenshot looked at. No new screen.
Next: read seen-new / input-new / open-hid / iab-* vs new. If most "new" are open-hid or never seen-new, the real number of players is ~0 and the leak is traffic (owner levers). If seen-new but no input-new, people look and leave -> the clip promise vs first screen. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-29 (16:41 run) - Plink's name song: a sonic logo that says "Plink! Plink! Paint Parade!" (customer value: finding us + liking Plink)
Data first: no 12-29 play_data yet; pp 12-28 unchanged since the 05:41 run (new 13, tap1 1 ever, guide-plink 4, notap-7s 3, auto-demo 1, left-notap 2, no no-rrect / js-err). The new seen-new / input-new / open-hid diagnostics have not reported yet, so no more first-board changes before data says whether these opens are real people. Checked: touch taps (iPhone 13 emulation, touchscreen.tap) fire tap1 fine.
Built: Plink's own 5-note name jingle (G5 G5 E5 G5 C6 + soft bass) replaces the plain win arpeggio on every story win; the win card shows "♪ Plink! Plink! Paint Parade! ♪" with the words bouncing in time (still for reduced motion). On the Bandstand the first poke (then ~30% of first pokes) makes Plink sing it with a speech bubble. Same tune is meant as the clips' sonic logo (RUNBOOK Experiments).
Tracking: song-hear (first time a player hears it, once), song-poke (vr_collect.py pp list). All old events kept.
Research: Bugsnax (catchy name theme song = viral hook; free on PS Plus still outsold the studio's previous game) -> GAME_IP_STRATEGY #104.
Tested (Playwright chromium via local http, ?s=tt fresh storage, 390x844 + 1280x720): qa_journey real-tap greedy bot cleared Ch1 boards 1-2 on both sizes, 0 console errors; win card + Bandstand song bubble screenshots looked at (no overlap).
Next: read seen-new / input-new / open-hid / iab-* vs new; fix the biggest real leak first. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-30 (05:41 run) - "TAP TO PAINT!" game button on the grey picture (customer value: first minute; leak new -> tap1)
Data first (12-29 file vs 12-28): new 13->15, seen-new 2, input-new 0, ua-bot 1, left-notap +2 (left-notap-v3 1), open-hid 0, no js-err / no-rrect. So of the 2 new opens 1 was a bot and the other was a person who looked 3-10 s and did not touch the screen at all (not even off the board). Finding from first-frame screenshots: the cold open starts with cutscene captions ("Hue Town loves colour!" / "Then the Grey came...") over the picture, then the guide (ring, hand, Plink) is small and low under the board - the eyes are on the picture, which may still read as "a video".
Built: until the first tap on the cold-start board, a big pulsing rainbow 3D button "TAP TO PAINT!" sits on the middle of the grey picture (after the cutscene, ~3 s), with "Free game · no download" under it. Any tap still sends the ringed blob; the button goes at the first tap. Still for reduced motion.
Tracking: paint-btn (button shown, once), paint-btn-tap (first tap landed on the button) (vr_collect.py pp list). All old events kept.
Research: Pokémon Friends (FoxData opinion: small free game = franchise anchor, judge by engagement not ARPU) -> GAME_IP_STRATEGY #107.
Tested (Playwright chromium; localhost + fake-host route capturing abacus hits; 390x844, 390x664 in-app size, 1280x720): button shows at 3 s, click on it -> blob sent, hits paint-btn / tap1 / paint-btn-tap / tap-any; qa_journey real-tap greedy bot cleared Ch1 boards 1-2 on 390x844 and 1280x720; 0 console errors; screenshots looked at.
Next: read paint-btn / paint-btn-tap / input-new vs seen-new. If people still do not touch, the problem is the clip promise or traffic quality (owner levers). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-30 (16:41 run) - New Year with Plink: come-back gift + a 2027 wish (customer value: staying / reason to return on day 2)
Data first: no 12-30 play_data yet; pp 12-29 unchanged since the 05:41 run (new 15, seen-new 2, input-new 0, ua-bot 1, tap1 1 ever). No more first-board changes before paint-btn / input-new data lands.
Built: Dec 31 - Jan 3 only, once, on the Bandstand for players who painted at least 1 board (or played a run): a card "Bye bye 2026!" (Dec 31) / "Happy 2027!" (Jan 1-3) with paint fireworks around Plink in the Party hat; free gift Party hat (put on) + 5 paint stars, never sold; "Make a wish for 2027": More colour! / More friends! / Find the Grey! -> Plink answers, then "Show my Bandstand". Fireworks on the Bandstand these days (off for reduced motion). New cold-start players are never interrupted (needs Ch1 board 1).
Tracking: ny-card, ny-hat, ny-wish-1/2/3 (vr_collect.py pp list). All old events kept.
Research: Winter LiveOps (Royal Match Festive Collection / MONOPOLY GO! earned-only tokens) -> GAME_IP_STRATEGY #109.
Tested (Playwright chromium via local http; clock set to 2027-01-01 390x844 and 2026-12-31 1280x720, returning save): card shows after the streak card, wish works, hat on, stars 6->11, Bandstand fireworks; on 2026-12-30 no card; qa_journey real-tap greedy bot cleared Ch1 boards 1-2 on 390x844 and 1280x720; 0 console errors; screenshots looked at; portal builds.
Next: read paint-btn / paint-btn-tap / input-new vs seen-new and ny-card / ny-wish-N; fix the biggest real leak first. If many wish "Find the Grey!", put the Grey mystery first in Chapter 6 + clips. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-31 (05:41 run) - Plink shows the magic at 5 s, the button at 1 s (customer value: first minute; leak new -> tap1)
Data first (12-30 file vs 12-29): new 15->16, seen-new 2->3, paint-btn 1 (first), ua-bot 1->2, left-notap-v3 1->2, input-new 0, tap1 still 1 ever. So the one real new visitor saw TAP TO PAINT and left after 3-10 visible seconds without touching - before the 10.5 s demo ever ran. Traffic is still ~1 real person a day (owner levers are the biggest leak).
Built: on the cold-start board (1) the TAP TO PAINT button now shows from 1 s (during "Then the Grey came..."), was 3.2 s; (2) Plink's demo move (grey -> colour, "Look! Like this!") comes at 5 visible seconds, was 10.5 s; the button hides for 2.7 s during the demo so the colour coming back is seen, then returns with "Now you! Tap anywhere!"; the 7 s "Tap anywhere! Go!" line is skipped when the demo already ran (notap-7s still counted).
Tracking: auto-demo5 (demo ran at the new 5 s timing), demo-tap5 (first tap after the 5 s demo) (vr_collect.py pp list). All old events kept.
Research: Tamagotchi's 1999 6-billion-yen overproduction loss + revival by friend-linking (Connection 2004) -> GAME_IP_STRATEGY #112.
Tested (Playwright chromium; fake-host route serving the repo at the live URL, abacus hits captured; 390x844 + 1280x720): button at 1.5 s, demo at 5 s with the picture visible, button back at 8.6 s; hits auto-demo, auto-demo5, notap-7s, then on a tap tap1 + demo-tap1 + demo-tap5; qa_journey real-tap greedy bot cleared Ch1 boards 1-2 on both sizes; 0 console errors; screenshots looked at.
Next: read auto-demo5 / demo-tap5 / left-notap-v* vs seen-new. If people now stay past 5 s but still never touch, the first screen is fine and the problem is who comes (clip promise / traffic). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2026-12-31 (16:41 run) - "Plink asks you": one small question a day that Plink remembers (customer value: staying + liking Plink)
Data first: no 12-31 play_data yet; pp 12-30 unchanged since the 05:41 run (new 16, seen-new 3, paint-btn 1, tap1 1 ever, ret-d1 1). No first-board change before auto-demo5 / demo-tap5 report. Reason for this build: the data rule (GOALS 12-31) says people like Plink when he talks TO them (TALK Shorts 200-513 vs gameplay 0-4); in the game he only talked in one-line bubbles.
Built: after Ch1 board 1, the Bandstand's dashed slot (above Story; before Visitor/Vote) shows "Plink asks you something! One tap · a new question every day". The screen: big Plink with a big speech bubble asks one A1 question (12 in order: your colour, cats or dogs, morning or night, what I paint next, can you dance, is the Grey bad or sad, rain, should I sing, big or small parade, breakfast, who is braver, will you come tomorrow); 2-4 one-tap answers (colour answers are coloured buttons); Plink answers in his voice ("Blue! Like the sea!"; "Should I sing?" Yes -> he sings his name song), "Plink will remember it!", then Paint with Plink / Back to the Bandstand. He says it back later: greeting "Hi, Blue friend!" for players without a name, and ~30% of first pokes. One question per day, missed days never lost, never sold, no reward.
Tracking: home-tile-talk, talk-open, talk-ans, talk-day2, talk-day5, talk-story, talk-col-1..4, talk-grey-1..3 (vr_collect.py pp list). All old events kept.
Research: Pusheen's Place (Apple Arcade 2026-10, "she never speaks") -> GAME_IP_STRATEGY #114.
Tested (Playwright chromium via local http): returning save 390x844 + 1280x720: tile shows, question, coloured answers, reply bubble, tile gone after answering, "Hi, Blue friend!" greeting; qa_journey real-tap greedy bot (?s=tt fresh) cleared Ch1 board 1 on both sizes and reached the Bandstand with the new tile; 0 console errors; screenshots looked at.
Next: read talk-open / talk-ans / talk-day2 vs ret-d1 and the first-board numbers (auto-demo5, demo-tap5). If talk-day2 > 0, add more questions + let answers change the Bandstand (favourite colour bunting). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2027-01-01 (05:41 run) - No more watching at the end of a board: story boards fast-forward when nothing is left to tap (customer value: first minute; leak tap1 -> board-1)
Data first (12-31 file vs 12-30): the 5 s demo worked once: auto-demo5 2, demo-tap5 1, input-new 1, tap1 1->2 ever; that player went on: b1-tap3 1, b1-half 1, then left-b1 1 (no b1-almost, no ch1-fail). seen-new 3->5 (open-hid 2, ua-bot 2). So the leak moved one step: a real player tapped and left board 1 between 50% and 80%.
Finding (bot at human pace, 0.9 s per tap): the columns run out at ~60%; then for 6-8 s (about 40% of board 1) the player can only watch the last blobs loop the belt, slowed to 0.6x at "LAST N" - nothing to tap, looks stuck.
Built: on story boards, when every column is empty and blobs are on the belt, the belt runs ~2.4x (capped so no cell is skipped on slow phones; replaces the 0.6x slow-down there) with a pulsing "▶▶ Zoom! Watch the paint fly!" over the empty columns and Plink "Zoom! Watch them go!". Endless (Parade Practice) unchanged.
Tracking: b1-ff (fast-forward happened on board 1) (vr_collect.py pp list). All old events kept.
Research: first-level dead time / FTUE pacing - already in GAME_IP_STRATEGY (#66 CHI PLAY "deal-breaker" annoyances, #96) - no new line.
Tested (Playwright chromium via local http, ?s=tt fresh): watch phase after the last column 6-8 s -> 0.8-1.2 s (4 runs each); qa_journey real-tap greedy bot cleared Ch1 boards 1-2 at 390x844 and 1280x720, 0 console errors; fast-forward screenshots looked at (both sizes, no overlap).
Next: read b1-ff / b1-almost / ch1-board-1 vs b1-half. If players still leave mid-board, shorten board 1 (fewer pixels) or let a tap during the watch phase do something (Plink drum hit). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2027-01-01 (16:41 run) - "Am I a blob... or a drum major?" - the clip's comment ask answered in the game (customer value: liking Plink + one Plink in clips and game)
Data first: no 01-01 play_data yet; pp 12-31 unchanged since the 05:41 run (new 18, seen-new 5, tap1 2 ever, b1-half 1, left-b1 1). No first-board change before b1-ff / ch1-board-1 report (fast-forward shipped this morning).
Why: the new BLOB clip gag ("I am NOT a blob! I am a drum major. Very serious.") ends with "Blob or drum major? Comment!" - 0 comments on 26 clips, so the 01-03 canon slot has no fan signal. In the game one tap is easier than a comment.
Built: "Plink asks you" now asks this question FIRST (before the 12 daily questions, same one-question-a-day rule; players who already answered today get it tomorrow): A blob -> "A BLOB?! ...Okay. A LITTLE blob." (he wobbles) / A drum major -> "YES! Very serious! ...Oops. I wobbled." / Both! -> "A drum major blob! I like it!". He remembers it (greeting/poke: "Drum major Plink, ready! Very serious." or "I am a LITTLE blob. You said so!"). Bandstand pokes can now say "I am NOT a blob! ...wobble." / "Drum major! Not a blob!".
Tracking: talk-blob-1/2/3 (vr_collect.py pp list). All old events kept.
Research: fan votes that become canon - already GAME_IP_STRATEGY #78 (Splatoon Callie vs Marie) - no new line.
Tested (Playwright chromium via local http): qa_journey real-tap greedy bot (?s=tt fresh) cleared Ch1 board 1 at 390x844 (then Bandstand) and boards 1-2 at 1280x720, 0 console errors; returning save: tile -> blob question -> answer -> reply bubble + wobble, S.tkB saved, daily counter not used; screenshots looked at (both sizes, no overlap).
Next: 01-03 canon slot uses talk-blob-N + clip comments (if players pick "drum major"/"both", make the proud-but-wobbly quirk canon). Read b1-ff / ch1-board-1 vs b1-half; fix the biggest real leak. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2027-01-01 (17:40 run) - deep analysis 4: no dead taps on the picture (story board 1 + later boards)
Why: fresh-eyes naive play (headless 390x844, taps on the picture, the place the tutorial points to with 'Tap anywhere to send a blob' + TAP TO PAINT): the first tap sent a blob, then 60 more taps on the picture did nothing (only the blob columns take taps after tut step 0; no hint says so). Data: the only new player who tapped on 12-31 did b1-tap3 -> b1-half -> left-b1; cumulative pp tap1 2 of new 18.
Built: (1) on the tutorial board (tut != null), a tap above the blobs that hits nothing sends the most useful blob (front colour with the most exposed pixels, else a slot with one, else the best column) - tap-any2; after 3 taps Plink says 'Yes! Or tap a blob below!' once. (2) On later story boards a dead tap on the picture makes Plink say 'Tap a blob below!' once per board (dead-tap). Column/slot/near taps unchanged; saves untouched (new flags S.ta2, S.dt1 only).
Tested: naive picture-tapper clears board 1 in ~4.5 s (was stuck at 1 blob), win screen -> Next -> board 2 shows the pointer bubble, board 2 cleared by column taps, returning-player reload OK, 0 page errors. Events added to TremenVR tools/vr_collect.py.
Judge: b1 completion (ch1-board-1 / tap1) and left-b1 over the next 7 days.

## 2027-01-02 (05:41 run) - No dead air before the first tap: Plink keeps painting for watchers (customer value: first minute; leak new -> tap1)
Data first (01-01 file vs 12-31): new 18->20, seen-new 5->7, tap1 2->3, left-notap 6->7 (v30 +1), one new tapper used the 01-01 picture-tap fix (tap-any, tap-any2, b1-tap3) then idle-b1 -> left-b1 (board 1 itself is ~7 s for a naive tapper, so not a length problem). Biggest leak by count is still before the first tap: 5 of 7 seen new players never tapped; left-notap-v10/v30 stayed 10-30+ s.
Finding (headless 390x844, no taps): after the 5 s demo the picture stood still at 13% from ~8 s on - nothing moved, nothing new was said.
Built: after the demo, if still no tap, Plink sends the most useful blob every 3.5 s (9 / 12.5 / 16 / 19.5 s visible) with a line ("One more! See?", "Colour is back! Your turn!"), stops at 45% painted with "Half done! Now YOU finish it! Tap!"; the TAP ring, TAP TO PAINT and "Tap anywhere" hint stay on. Any tap takes over as before. Also: vibration only after a real user gesture (Chrome logged a console error when Plink's auto moves buzzed).
Tracking: auto-more, auto-more2, more-tap (vr_collect.py pp list). All old events kept.
Research: playable-ad / first-minute-as-demo - already GAME_IP_STRATEGY #95 (On Ice!) and #64/#65 - no new line.
Tested (Playwright chromium via local http, ?s=tt fresh): watcher run 390x844 + 1280x720: 13% -> 46% by 17 s, prompts stay, 0 console errors; late tapper (first tap at 14 s) clears board 1; qa_journey real-tap bot cleared Ch1 board 1 on both sizes (ch1=1), 0 errors; screenshots looked at.
Next: judge auto-more / more-tap vs seen-new and left-notap-v10/v30. If watchers still leave, make Plink bigger on the first screen (clips show him big; in game he is a small icon). Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.

## 2027-01-02 (16:41 run) - The colour coming back is no longer hidden: TAP TO PAINT moves off the picture after the demo (customer value: first minute; leak new -> tap1)
Data first: no 01-02 play_data yet; pp 01-01 unchanged since the 05:41 run (new 20, seen-new 7, tap1 3, auto-demo5 4, left-notap 7). Biggest leak by count stays before the first tap.
Finding (headless 390x844, no taps, screenshots at 1.5/4/7/12 s): the big TAP TO PAINT button sat on the middle of the picture for the whole watch phase, so Plink's 5 s demo and his auto moves (05:41 run) painted UNDER the button - a watcher saw a button over a grey cake, not the magic.
Built: once the demo has run, the button (slightly smaller, 220x56, no 'Free game' strip) moves to the empty slot row (logical y 432), drawn on top of the slots; the 'TAP!' word over the first blob hides while it is there (ring, hand and big Plink stay). Before the demo it stays on the picture as before. Any tap still works, paint-btn-tap still counted on the button.
Tracking: paint-btn-lo (vr_collect.py pp list). All old events kept.
Research: Unity playable best practices (show the gameplay, keep the action visible) - already GAME_IP_STRATEGY #95/#64/#65 - no new line.
Tested (Playwright chromium via local http, ?s=tt fresh): watcher screenshots 390x844 + 1280x720 - picture fully visible at 7-12 s with the button under it, no overlap with the hint bar; late tapper on the moved button at 11 s -> tap1, tut step 1; qa_journey real-tap bot cleared Ch1 boards 1-2 on both sizes, 0 console errors.
Next: judge paint-btn-lo / more-tap / tap1 vs seen-new. If watchers still leave, make Plink bigger on the first screen. Still blocked on traffic: owner CrazyGames upload + game link (?s=tt / ?s=ig) in TikTok/Instagram bio.
