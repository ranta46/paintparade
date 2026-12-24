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
