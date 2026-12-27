# Plink - Paint Parade's character IP (owner idea, 2026-12-19)
Owner's idea: the posts become **character game commentary** (a character plays/reacts to Paint Parade), and the **same character lives inside the game**.
Why: builds an IP (likeability, future goods/intangible sales) and gives people a reason to play THIS game ("I want to play with Plink").

Status (2026-12-19): owner said build it now, improve the design later from data. Plink is LIVE in the game (header, speech bubbles on board start / combos / last pixel / clear / game over). Every clip is now Plink commentary.

## Canon (Claude decides and evolves from data; keep consistent everywhere)
- Who: Plink, a rainbow paint blob, leader (drum major) of the paint parade. Tall dark hat with pixel plume, paintbrush baton, paint drips as feet.
- Personality: loud, cheerful, competitive, overreacts to combos, cannot stand "the last pixel" being stuck. Never mean to the player; teases, then cheers.
- Belief: "Every colour gets its turn." Loves order and teamwork of the blobs.
- Catchphrase: "Pop it!"  Loss line: "One more parade!"
- Role (CHANGED 2026-12-27, weekly canon change #2): Plink is YOUR host - he talks TO the viewer/player as his helper ("Hey! You! Yes, YOU!", "Help me!", "YOU did it!", "Your turn now!"). Clips are loud by default (calm/deadpan only as a short beat).
- Voice: short, simple English (A1-A2), high energy. Same voice in every video (settings below, FIXED).
- Two sides of Plink (Duolingo "wholesome unhinged" split, 12-20): in clips Plink is LOUD and overreacts (screams at the last pixel, "NO NO NO!" on a loss); inside the game Plink is the warm coach who cheers and helps ("Slot blobs, GO!").

## Build plan (approved by owner: just do it)
1. Clips: gameplay + Plink in a corner reacting live (voice + caption), hook = Plink's reaction in the first second (reaction formats). Length 20-35 s.
2. In game: Plink appears on the home screen, cheers combos, reacts to "last pixel" and game over ("One more parade!"), daily challenge hosted by Plink.
3. IP pillars tracked: numbers, monthly revenue, likeability (comments about Plink, shares, saves).

## Voice (FIXED 2026-12-20 - never change)
- Engine: piper-tts (pip `piper-tts`), run as `python3 -m piper`.
- Model: **en-us-amy-low** from the rhasspy/piper GitHub release v0.0.2: https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-en-us-amy-low.tar.gz
  (huggingface is blocked from the cloud run; the GitHub release works). Extract to /home/claude/voices/voice-en-us-amy-low/ (or set PLINK_VOICE to the .onnx path).
- Settings: `--length-scale 0.85`, speaker 0, default noise. Post: ffmpeg `asetrate=16000*1.26,aresample=48000,atempo=1.05/1.26,highpass=f=120,acompressor=threshold=-18dB:ratio=3` (= +4 semitones, 5% faster, bright cartoon blob).
- Code: marketing/plink.py (VOICE_* constants). Music is ducked to 45% under every line.

## Lines (canon, used in clips and game)
smug open (12-21): "Relax. I never lose.", "This board is easy.", "Watch a pro.", "Easy. Watch me.", "I can do this blindfolded." · smug end: "...one more parade." (deadpan), "Told you." · stare (12-22, silent deadpan): "...come on.", "...hm.", "...pop it." ·
open on a win: "YES! POP IT!", "ZERO! YES!", "WOOO! Pop it!" · open on a loss: "NO NO NO!", "Nooo! My parade!" · board start: "Board N! Let's parade!" · new row: "New row! Hurry!", "Ahh! The rows!" ·
big combo: "Pop pop pop!", "On fire!", "Unstoppable!" · last pixels: "Last one... come on!", "So close!" · clear: "YES! Parade time!", "So clean!" · loss: "Nooo! One more parade!" · in game coach: "Slot blobs, GO!"

## Look in clips
(12-22) Left side, feet at 76% height (out of the TikTok/Reels UI zone), R=104 px on 1080x1920 (132 in stare clips, with deadpan half-closed eyelids "flat" / sideways "glance" moods), hops on every new line, squash while talking, moods hype / shock / smile, white speech bubble (red text when shocked), "PLINK" name tag.

## Change log (one change per week, from data)
- 2026-12-20 (week 1): voice fixed; first clips with Plink commentary (21:40 reveal 24 s, 12-21 12:20 fail 13 s). In game: Plink fires leftover slot blobs and says "Slot blobs, GO!". Likeability baseline before Plink: ~0 (0 shares, 0 saves, 1 real comment in ~4,200 TT+IG views over 7 days).
- 2026-12-21 (week 1, clip lines only, canon unchanged): first Plink scream open (12-20 21:40) had IG skip 81% and 0 likeability at 12 h. Added a calm, over-confident side of Plink (fits "competitive") for clips: boast at 0 s -> board humbles him -> deadpan "...one more parade." (Volume Dec 2026 earnest-setup/deadpan format). Next canon change allowed from 12-27; candidate: a rival blob for a two-character show if Plink gets any comments.
- 2026-12-22 (week 1, clip behaviour only, canon unchanged): data picked the calm side: smug open IG skip 66% vs scream opens 81% / 88%. Scream opens dropped for 2 weeks; added a silent deadpan "stare" Plink (moods flat/glance, almost no words) from the Dec 2026 silent-face-caption trend; Plink moved to the left safe zone in clips. Likeability still 0 per 1,000 views on all 3 Plink clips (no Plink comments, shares, saves). Next canon change allowed from 12-27.
- 2026-12-23 (week 1, clip structure only, canon unchanged): data split by network: calm Plink keeps IG (skip 67-75%, stare avg watch 5.5 s) but TikTok fell to 54 / 53 / 35 views vs loud Plink 255 / 168. New FLASH structure: loud visual payoff + deadpan line first, then calm boast. Plink now ends every clip inviting people: "Search Paint Parade!" on the game-name end card. Likeability still 0 / 1,000 views after 5 Plink clips. Decision for the 12-27 canon slot: if likeability stays 0, redesign Plink's role (candidate: rival blob duo / Plink talks to the viewer), not just lines.
- 2026-12-24 (week 1, clip role only, canon unchanged): Plink gets his STORY role in clips: he reacts to Hue Town going grey ("Hue Town went grey?!"), uses the game's board lines, and introduces each resident ("Scoop joins the parade!") + the open mystery "Who IS the Grey?". Why: 0 likeability after 7 commentary clips; a character with a goal and friends is what Cut the Rope / Genshin sell. Same look, same fixed voice. Result: judge 12-26 (likeability, IG skip vs 62.5%). Canon slot 12-27 still open.
- 2026-12-24 (lore, look unchanged): Chapter 3 end shows the Grey for the first time: a GREY blob that looks like Plink, with a grey drum and grey baton; it runs away. Open mystery (twin? shadow? old drum major?) - never answer it in clips; clips may show the grey look-alike only as a silhouette/run-away moment.
- 2026-12-24 (game cosmetics, canon unchanged): players may dress Plink with optional outfits (Party hat, Flower crown, Crown, Red/Star cape, Gold/Rainbow baton). The canon look in clips and art stays the drum hat with no cape/baton unless a clip is about dress-up.
- 2026-12-24 (lore, look unchanged): Chapter 4 "Sunny Harbor" end: the grey look-alike sits alone on the drum stage, looks up and says one word, "...Plink?", then the fog takes it. Plink: "It knows my NAME?!". The Grey knows Plink - still never answer who it is.

- 2026-12-24 (lore, look unchanged): "Plink's Notes" - 14 daily diary clues by Plink about the Grey (small grey footprints like his, a sad slow drum, the same tiny star scratch on both batons, an old photo of two blobs - one too grey to see - holding Plink's hat, a note "Plink, do you remember me?", Bibi: the first parade had TWO drum majors). Clues only - still never answer who the Grey is.
- 2026-12-25 (lore, look unchanged): Chapter 5 "Misty Hills" end: the grey look-alike leaves a tiny grey hat - Plink's drum hat but child-size - and says "You forgot me." Plink: "My old hat?! Who ARE you?!". Hints the Grey knew Plink when Plink was small; still never answer who it is.
- 2026-12-25 (clip role only, canon unchanged, look/voice unchanged): Plink as GUESS host - asks viewers "What IS this?" / "Guess! Comment it!" and reveals "It's a snowman!" (guess-along quiz host like the AEON Mall Akinator VTuber). Why: likeability is 0 after 9 Plink clips and the missing piece is comments; a host who talks TO the viewer invites them. Result: judge 12-27 (comments per 1,000 views). The 12-27 weekly canon slot stays open.
- 2026-12-26 (clip role only, canon unchanged, look/voice unchanged): Plink as RANKER - ranks his parade members #N -> #1 with one loud verdict each ("Chili! Spicy! Too spicy!") and asks "Who is YOUR number one?". Why: Volume reverse countdown 35x; Marcel's lab: loved mascots give fans "room to play"; likeability still 0 after 12 Plink clips; TikTok views fell with calm Plink (median 112 vs ~250 loud/pre-Plink). Result: judge 12-28 (member-name comments, TT vs 112). Weekly canon slot opens 12-27.
- 2026-12-27 (week 2, CANON CHANGE: role): Plink becomes the viewer's HOST - he talks TO "you" in every clip and treats the viewer as his helper ("Hey! You! Yes, YOU!" -> "Help me!" -> "You're doing it!" -> "YOU did it!" -> "<member> joins the parade!" -> "Your turn now!" -> end card "Play with me! Search Paint Parade!"). Loud register is the clip default. Look and fixed voice unchanged. Why (data): 0 comments on 14 Plink clips; GUESS long (Plink asks the viewer "Guess! Comment it!") TT 157 = best TikTok since 12-21; calm/third-person clips 28-55 on TT; first 2 shares ever went to a clip that asked about helping Plink (story short 12-25 12:20); refs: Duolingo talks to you, yotrends Dec 26 top trend = kids' character cartoons. In game the coach already speaks to the player (name greeting) = now one Plink in both places. Result: judge 12-29 (TT views vs 7-day median 101.5, comments, shares, src-*). Next canon change allowed from 01-03.
