# Paint Parade premortem (2026-12-12)

Imagine it is December 2027 and Paint Parade failed: it never got near ¥1B a year. Why? Each failure below has what we did about it.
Status: DONE = in the game/clips now · RULE = written into the daily run · OWNER = needs the owner (accounts, money) · WATCH = we track a number.

## 1. Nobody came
| Why it failed | What we do | Status |
|---|---|---|
| Links don't work on TikTok/IG; nobody types a URL | link in bio (owner), clickable links on YouTube/Threads/Bluesky/Pinterest, link as first comment on Instagram, ?s=<network> on every link to see which network brings players | RULE + OWNER |
| Clips looked like boring gameplay, no hook in the first second | flash-forward: every clip opens on its payoff (0.8 s), big text from frame 1, 7-12 s length | DONE |
| Same-looking videos every day, viewers got bored | 7 formats (clear, combo, legendary, close, climb, quiz, daily), 5 board themes, random boards, rotating hooks, never the same format twice in a row | DONE + RULE |
| Robot-perfect play has no tension, no fails | half the recording sessions play sloppy on purpose, real losses and near misses | DONE |
| No comments, so the algorithm never pushed it | "Which blob goes first?" quiz format, captions end with a question | DONE + RULE |
| Only our own accounts, no other doors | list the web build on free game portals: itch.io, Newgrounds, CrazyGames, Poki (accounts = owner) | OWNER |
| Posting stopped silently | daily task + "both slots must have a post even if a step fails" | RULE |

## 2. People came but left in 30 seconds
| Why | What we do | Status |
|---|---|---|
| Menus, popups and a daily bonus before playing | first visit drops straight into play (tutorial board), menus only after the first run | DONE |
| Rules unclear | 3-step tutorial on board 1, How to play in settings | DONE |
| Too easy, no tension, felt like a time-killer (bot cleared 9 boards in 2 min) | rising rows: from board 2 a new pixel row pushes in from the top on a timer, overflow ends the run; fewer slots (5 -> 4 -> 3) and a smaller belt (5 -> 4) on later boards | DONE |
| Too hard after the change | watch `board-N` and `end` events; tune `creepEvery`, `baseSlots`, `beltMax` weekly | WATCH |

## 3. They played once and never came back
| Why | What we do | Status |
|---|---|---|
| No reason to return | daily streak calendar, daily shared board, free pack every 8 h, sticker album | DONE |
| Web game is forgotten (no app icon, no push) | add-to-home-screen tip/button after the 2nd run, installable web app | DONE |
| Content runs out | boards are generated forever; 30 powers; weekly game update from data | DONE + RULE |

## 4. They never shared
| Why | What we do | Status |
|---|---|---|
| Sharing was text only | score card image (1080x1350) shared straight to apps, or saved | DONE |
| No reason to send it | challenge link: friend plays the exact same boards with your score to beat | DONE |

## 5. Plenty of players, but no money later (ads ignored, nobody pays)
| Why | What we do | Status |
|---|---|---|
| Nothing worth watching an ad for | the moments that will become rewarded ads already exist (keep going after a loss, reroll powers); we count how often players WANT them but lack coins (`revive-short`, `reroll-short`) and use them (`revive-use`, `reroll-use`) = proof of ad demand before we switch ads on | DONE + WATCH |
| Game too easy, so nobody needs a revive | rising rows + fewer slots create real losses | DONE |
| Web players earn far less than app players | move to iOS/Android (wrap the same game) when monetization starts; guardian handles store accounts | OWNER (later) |
| Audience from low-ad-value countries | English hooks, post times hit US evening/Japan noon, check country mix once analytics allow | WATCH |
| Players hate aggressive monetization | rewarded ads first, interstitials only between runs and never in the first runs, no pay-to-win | RULE (later) |
| Nothing to buy | cosmetics (blob skins, belt themes) as the first purchases; themes already exist in code | later |

## 6. We kept polishing a game that could never hit
| Why | What we do | Status |
|---|---|---|
| Sunk cost on one prototype | GOALS.md decision rules: D1 < 20% at 2 weeks = rework core; flat DAU + D7 < 8% at 1 month = build the next game in parallel | RULE |
| Genre loyalty | owner rule: only money counts, the game may become anything | RULE |

## 7. Operations and legal
| Why | What we do | Status |
|---|---|---|
| Claude usage ran out and the Hush channel stopped | game runs stay lean; if weekly usage nears 80 %, pause the game task before Hush | RULE |
| Store/legal trouble when monetizing | no cash-out, odds shown for any paid random item, no complete-gacha, guardian signs contracts | RULE |
| Someone copies the game | speed of updates and our own brand (Lanternfold) are the moat; names and art are original | WATCH |

## Review
Redo this premortem every 4 weeks in the daily run (first: 2027-01-09) with real numbers, and add any new failure path we see.
