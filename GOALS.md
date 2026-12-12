# Paint Parade: goals (set 2026-12-12)

Purpose: the money engine that funds the owner's VR attraction business. The aim is very large revenue.
Every decision on this game is judged by one question: does it move us toward the numbers below?

## Owner's standing rule (2026-12-12)
**Money earned is the only thing that matters for this business, not the game genre.** The current game (paint blobs shooting
pixels) is just a starting point. Change anything based on data, even into a completely different kind of game, and when better
tech lets us make a higher-quality game, switch without asking. A year from now none of today's prototype needs to remain.
(Legal limits still apply: no cash-out, odds shown for paid random items, no "complete gacha". Monetization starts only when the owner says.)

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

## Decision rules
- At 2 weeks: D1 return under 20% -> the core loop is not fun enough; rework it before chasing more players.
- At 1 month: DAU growth flat and D7 under 8% -> start building the next game in parallel (portfolio).
- A game that reaches D1 35%+ and D7 15%+ gets all the effort.
- Every weekly review: report the table above (actual vs target), then ship at least one improvement.

## Measurement (anonymous, no personal data)
GoatCounter site `thehush`, events under `/pp/`:
`new` first visit · `day` daily active · `ret-d1` / `ret-d7` / `ret-d30` / `ret-w1` returns · `run-normal` / `run-daily` / `run-challenge` runs started · `board-N` boards cleared · `end` run ended · `share` share opened · `chal-open` challenge link opened.
