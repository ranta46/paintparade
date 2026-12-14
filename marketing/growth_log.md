# Paint Parade growth log
Targets: GOALS.md. One block per run, newest first.

## 2026-12-14 (run 10:10 JST)
| Metric | Actual | 2-week target (12-26) |
|---|---|---|
| Players total | unknown (no works.pp in TremenVR play_data yet; abacus blocked from cloud) | 1,000 |
| DAU | unknown | 100 |
| D1 return | unknown | 30% |
| Shares per run | unknown | 3% |

Social (Metricool, 3 posts live):
| Post | Format | IG views | IG avg watch | IG skip 3 s | TikTok views |
|---|---|---|---|---|---|
| 12-12 21:40 "So satisfying." | clear | 606 | 3.4 s | 65% | 0 |
| 12-13 12:20 "This power breaks the game." | legendary | 95 | 1.2 s | 93% | 0 |
| 12-13 21:40 "Only 1 order works." | quiz | 159 | 1.9 s | 91% | 0 |
TikTok: 0 views on all 3 posts -> account-level problem (new/personal account, posts not distributed). Owner told to check the TikTok app.
Instagram: "clear / So satisfying" wins on every number (first-reel boost may inflate it; 3 posts is thin).
Improvement shipped: cut.py now cuts 2 clear variants per session and weights the hook "So satisfying."; RUNBOOK rule: 21:40 (prime) = best format so far,
12:20 = least-used format (explore). Posts: 14 21:40 clear, 15 12:20 combo, pin 15 18:00 clear (owner confirmed Pinterest).
Today 12:20 fail post: TikTok title address removed (experiment 1/3).
Next: if clear keeps beating others on IG for 3 more posts, make it 2 of 3 slots; re-check skip rate target <50%.

## 2026-12-13 (run 10:10 JST)
| Metric | Actual | 2-week target (12-26) |
|---|---|---|
| Players total | unknown (GoatCounter blocked from the cloud run) | 1,000 |
| DAU | unknown | 100 |
| D1 return | unknown | 30% |
| Shares per run | unknown | 3% |

Social (Metricool, first post 12-12 21:40 JST): TikTok "So satisfying" = 0 views, 0 likes after ~13 h. YouTube: no data yet.
Instagram/Threads/Bluesky not checked yet (only 1 post live).

Clips: recorded 2 sessions (sloppy 0.3 and 0.55). Bot never lost in the first and lost once on board 5 with 85 px left in the second,
so the "close" format (<=12 px) never fires. -> Improvement: new **fail** format ("The rows got me on board 5.") cut from any real loss.
Posts: 13 21:40 = quiz, 14 12:20 = fail (both replaced the pre-booked clips made before rising rows / address end card / source tags).
Also fixed captions on 13 12:20, 13 21:40, 14 12:20: ?s=sv in text, ?s=ig first comment, TikTok title carries the address.
Quiz clips show no A/B/C labels, so quiz captions ask for the blob colour instead.
Pinterest: 2 pins still booked from 12-12 (13 & 14 18:00). Daily task prompt says no Pinterest until the owner confirms, so no new pins were made.

Next: once TikTok has views, compare formats. If TikTok stays at 0 views for 3 posts, suspect account limits (new account / personal) and tell the owner.
