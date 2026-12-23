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
