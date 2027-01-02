# Paint Parade: goals (set 2026-12-12)

> TOP RULE (owner 2026-12-25): the purpose is to maximise the customer's experience value. Read https://github.com/ranta46/TremenVR/blob/main/CUSTOMER_VALUE.md (the whole journey: finding us, first minute, use, paying, after buying, staying, sharing) and do at least one customer-value improvement per run.
> DATA RULE (2027-01-02 deep analysis 5, Plink TALK = SHORT + ONE JOB BY 5 s): the two TALK clips of 12-31 are one template (same face, same Psst line, same grey board), yet "day 1 of 2027" (pp_talk_day1, 15.5 s) = YouTube 864 views (channel best; public page 01-02 11:40 JST), IG skip 70.7 % / avg watch 4.0 s (best Plink reel since 12-24), while "psst... a message for YOU" (pp_talk_nye, 26.9 s) = YouTube 66, IG 10 views / 90 % skip, TikTok 134; "NOT a blob" (01-01) YT 46-67, IG 30, TT 23. Frame sheets: day1 gives the single job ("Day one job: paint it with me!") and the board starts filling at 5 s, the finished picture + HELLO 2027 at 10 s; nye spends 0-8 s on setup lines ("2026 made my town grey" / "But I have a plan") over a grey still board and paints at 8-14 s. RULES: (1) TALK clips <= 16 s; (2) by 5.0 s Plink has said the ONE job for the viewer and the board is filling (rule 01-01 (2) asks 1.0 s - keep aiming there; 5.0 s is the hard limit); (3) at most one setup line before the job line. Also checked: the chord bed works (01-02 EPISODE clips pp_ep1/ep2 never below -38 dB in 0-6 s; the 12-31 TALK renders still had -120 dB gaps at 1.9 / 2.4 s - made before the fix). Test: YT views >= 300 and IG skip <= 72 % on 3 of the next 6 TALK/EPISODE Shorts. UPDATE 01-02 deep analysis 6: "Plink is NOT a blob" (pp_blob 24 s; frame sheet: 3 setup lines "I am NOT a blob!" / "I am a drum major" / "Watch. Serious painting." over a still board until ~8 s, the job line "A blob who paints YOUR town!" only at 16 s) = YouTube "No views" ~20 h after posting (public page 01-02 17:40 JST), IG 30 / skip 78.6 %, TT 23 - a fourth clip that breaks (1)-(3) and the worst of the week; the rule stands. Also: day1 stayed at 865 (+1 in 6 h) -> a Plink Short gets its YouTube views in the first ~18 h; judge at 24 h.
> DATA RULE (2027-01-01 deep analysis 3, Plink first 3 s = SOUND + MOTION): IG 12-24..12-31 (Metricool): skip 64.9 % (best, plink_story_b "49 grey pixels") vs 73.5-91.8 % for the rest; TALK nye (12-31) 80 % / avg watch 1.6 s. Frame + 100 ms RMS sheets: story_b = board popping, score counting and combo numbers from frame 0, audio never below -20 dB in 0-5 s. TALK nye + BLOB = DIGITAL SILENCE (-120 dB) at ~1.9 s and ~2.3 s between the first two lines, the game window sits GREY and STILL for 0-7.4 s and Plink holds one pose 2-8 s; flash_reveal (91.8 %) cuts to a dark "10 SECONDS EARLIER" card at 1.5 s. Top blob Short (Hungry Blob matcha, 9.5M, 10 s): character fills the frame, food lifted to camera at 1.5 s, a crisp sound hit every 1-2.5 s, last frame = first frame. RULES: (1) NO DEAD AIR: no silence in 0-5 s; a sound event (pop, voice, beat) at least every 1.0 s - plinktalk.py now lays a soft chord bed under every Talk clip (shipped 01-01). (2) THE WINDOW MOVES BY 1.0 s: in TALK/BLOB clips the game window is in "play" (pixels popping, score climbing) from <= 1.0 s; never a grey still window for the first beat; Plink changes pose/face at least every 1.5 s in 0-6 s. (3) No text card / time-jump card ("10 SECONDS EARLIER", black card) in the first 3 s. Test: IG skip <= 70 % on 3 of the next 6 reels (current TALK median ~80 %); keep the frame-0 rule below.
> DATA RULE (2026-12-31 deep analysis 2, Instagram Plink): EVERY Plink reel 12-12..12-30 has IG skip 58-95 % and avg watch 1.4-4.4 s (Ranta 25-51 %, Hush 24-50 %). Frame sheet of 'Plink's number 1 wish' (12-29, skip 75.7 %): second 0 = the full game board, Plink ~1/10 of the frame in a corner, text over the board. The 12-31 TALK format fixes the size, but its frame 0 (pp_talk_nye) is a half-lidded face with NO bubble until 0.5 s and a quiet first 0.3 s. RULES: frame 0 = Plink's face >= 1/3 frame, eyes wide / mouth open, the first speech bubble already on screen, a sound (voice blip or pop) inside 0.2 s; never open on the board. Test: IG skip <= 60 % on 3 of the next 6 reels.
> DATA RULE (2026-12-31, YouTube Plink): gameplay screen recordings got 0-4 views; character Shorts where Plink talks to the viewer got 200-513 ("How did Plink end up here?" 513). RULES: stop gameplay-recording Shorts; every Short is Plink-led (face big, speaking to 'you'); no static end cards. Evidence: TremenVR/analysis/DEEP_ANALYSIS_LOG.md.

Purpose (CHANGED 2026-12-23 by the owner): the old "money only" rule is CANCELLED. Paint Parade is now a character IP business:
Plink! Paint Parade exists to grow Plink into an IP people love AND pay for (game + story + shorts + books/goods later).
Revenue still matters and still helps fund the VR business, but it comes from people loving the character, not from any game that happens to earn.
Every decision is judged by the 3 pillars: numbers (players, followers, views), monthly revenue, likeability of Plink.

## Owner's standing rule (2026-12-12, revised 2026-12-23)
Change anything based on data (mechanics, format, even Plink's look/personality: max 1 Plink change per week, logged, then consistent),
but always as Plink's game: switching to an unrelated game just because it might earn more is no longer allowed.
(Legal limits still apply: no cash-out, odds shown for paid random items, no "complete gacha"; we use deterministic shards anyway.
Real ads/payments start only when the owner says and has the accounts.)

## Final goal
- **Revenue: ¥1,000,000,000 per year (about ¥83M per month).**
- What it takes: about **130,000 daily players (DAU)** at about **¥20 revenue per daily player (ARPDAU)**, from ads + in-app purchases together.
- Honest note: that is hit-game scale. One game rarely gets there, so we run a portfolio: keep improving this one, and if it stalls, ship the next game fast and put everything behind whichever one wins.

## North-star metric
**DAU** (people who play on a day). Revenue later = DAU x ARPDAU, so until monetization we only grow DAU and keep players coming back.

## Phase 1: free, no ads, no revenue (now until the owner says to monetize, about 2027-03)
Spending must stay at ¥0.

| When | Players (total) | DAU | D1 return | D7 return | Shares per run |
|---|---|---|---|---|---|
| 2 weeks (2026-12-26) | 1,000 | 100 | 30% | - | 3% |
| 1 month (2027-01-12) | 5,000 | 300 | 30% | 12% | 5% |
| 3 months (2027-03-12) | 50,000 | 3,000 | 35% | 15% | 8% |

Also watch: boards cleared per run (fun depth), runs per player per day (target 5+), minutes per day (target 15+).

## Phase 2: stores + monetization (first 6 months after launch)
- iOS + Android store release, rewarded ads + interstitials + IAP (no-ads, cosmetics, boosters).
- Target at 6 months: **DAU 20,000, ARPDAU ¥15, about ¥9M per month.**

## Phase 3: scale (12 months after launch)
- Target: **DAU 130,000, ARPDAU ¥20, about ¥80M per month (¥1B per year).**
- Paid user acquisition only when one installed player earns clearly more than they cost to acquire (LTV > CPI x 1.3), and every budget increase is approved by the owner.


## App launch gates (decided 2026-12-13)
Why an app at all: the browser caps us on discovery (no store search, TikTok links not clickable), retention (weak notifications, easy to forget)
and money (AdMob rewarded ads + in-app purchases pay far more in apps). But an app does not fix a game people do not come back to.
- **Prepare now (no cost):** keep the game wrappable (one HTML file -> Capacitor), and keep store assets ready: icon, 6 screenshots, 30 s preview
  video, store text (EN/JA), privacy policy page. Target: app build + store submission possible within 2 days of a "go".
- **Gate A - Android release** (Google Play, one-time ~¥4,000, account in the owner's name once of age; guardian decides any money before that):
  the earliest day the account can legally be made AND web numbers show the game is worth it: D1 return >= 25% over 14 days with >= 300 players.
  If the numbers are not there yet, release Android anyway on **2027-03-01** as a discovery test (store search traffic), still free, no ads.
- **Gate B - iOS + monetization on** (Apple, ~¥15,000/year): Android D1 >= 30% and D7 >= 12% for 14 days with >= 1,000 installs,
  plus the owner's "start making money". Rewarded ads first, then IAP (no-ads, cosmetics).
- **No app spending if:** web D1 stays under 20% at the end of February after reworks -> change the game first (portfolio rule above).

## Decision rules
- At 2 weeks: D1 return under 20% -> the core loop is not fun enough; rework it before chasing more players.
- At 1 month: DAU growth flat and D7 under 8% -> start building the next game in parallel (portfolio).
- A game that reaches D1 35%+ and D7 15%+ gets all the effort.
- Every weekly review: report the table above (actual vs target), then ship at least one improvement.

## Measurement (anonymous, no personal data)
GoatCounter site `thehush`, events under `/pp/`:
`new` first visit · `day` daily active · `ret-d1` / `ret-d7` / `ret-d30` / `ret-w1` returns · `run-normal` / `run-daily` / `run-challenge` runs started · `board-N` boards cleared · `end` run ended · `share` share opened · `chal-open` challenge link opened.

## STRATEGY CHANGE 2026-12-22 (owner)
Character first: Paint Parade is rebuilt around Plink (ip/PLINK_GAME_DESIGN.md); Plink's story drives IAP + ad revenue.
A new Ranta game lives in ranta/ (ranta/DESIGN.md). Shared playbook: TremenVR/GAME_IP_STRATEGY.md.
Monetization hooks are built now; real ads/IAP switch on when the owner has the accounts and says go.
