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

## Experiments running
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
