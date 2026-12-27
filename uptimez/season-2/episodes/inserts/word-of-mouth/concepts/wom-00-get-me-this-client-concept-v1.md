# Word of Mouth #0 "Get me this client": concept v1 (22 Dec 2026)

His idea (22 Dec): Mr. Vale sees Ruby talk about Don and UptimeZ on TV and calls her: "Ruby, you have to get me this
client. I want him!" Ruby promises to bring him, and that is why she goes on the date with the Client.

**Place:** after E02 *Risen* (Ruby interviews Don), before E03 *The Terrace*. A prologue to the six episodes, about 14 s.
It keeps none of the eight beats: there is no podcast yet, only the bare room.

**What it gives the season.** In E03 Ruby lays a card by Sofía's contract, "Sign my friend instead." (D89, changed 27 Dec; the card says VALE ADS), and that card starts
the spoon and the wine. Until now nothing said why she carries it. Now the dinner is a job for Vale. E03 itself does not
change.

| # | ~s | Picture | Line (drafts, he picks) |
|---|---|---|---|
| 1 | 0-3 | The bare room, the cardboard table. **0:01: a piece of the ceiling lands on his shoulder.** He flicks it off with two fingers without a change of face | none |
| 2 | 3-5 | Push in: Ruby's show over him, Don pitching | Don: Want to be found? |
| 3 | 5-8 | Vale on the phone | Ruby. Get me this client. |
| 4 | 8-10 | Ruby in the studio, off air | The bald one? |
| 5 | 10-12 | Vale shuts his eyes for a moment | The one who pays him. |
| 6 | 12-14 | Ruby's on-air smile switches on | Dinner it is. (cut to E03) |

**The mechanism:** they talk about a romantic evening the way one orders a delivery.

**The dust.** All season he brushes off dust that isn't there. Here it is real: his ceiling is falling on him. The habit
comes from this room, and it stays when the room turns into a penthouse.

## Checked against the canon

- D89: he goes for the CEO's money and vanity; his orientation is never the joke. So the draft says "this client", not "I
  want him": right before "The bald one?" the second one could be heard as a joke about him. His call.
- S6 (Ruby doesn't love the Client): it now has two reasons, the ratings and the favour. **The Client never learns it.**
  Nobody else hears the call.
- G2: her smile switches on in the studio, with nobody watching. Sofía still learns that only in E15.
- E02 comes first: Vale can only see Don on Ruby's show after it.

## Have / need

| Have | Need |
|---|---|
| the bare room, the TV picture with Don, Vale on the phone (`vale_sting_phone_v1.py`), Ruby R17 and R24 | Ruby's mouth open on the phone (R17 has it closed); the falling plaster (code); the dust flick moved from the studio into this room (code, from take s2_v1); voices |

No Runway needed. Board: `wom_00_board_v1.py`.

## Picked and made (22 Dec, 22:17 "manau, kad nice")

Taken as his yes to the three proposals: "this client", its own short, the lines as drafted. Rough cut v1: `wom_00_cut_v1.py`
(14.9 s, a loop: the last shot is frame 0), `wom_00_ruby_v1.py` (Ruby's speaking faces on R17), voices in `voices00/`.
Checks: every line heard right in the mix (Whisper base), seam 0, -16.0 LUFS, -1.9 dBTP, bubbles in row `below`.
Not done: cold viewers, phoneme lips (the mouths follow loudness), music.

## Rough cut v2 (23 Dec), after an outside review (6.8/10, "re-cut, don't redraw")

His picks: build it; ending A **"Dinner. I'll wear something expensive."** (it pays off when E03 pours wine on the dress);
Vale's voice A (`bm_george`). `wom_00_cut_v2.py`, 11.2 s (15.2 s after the two notes below).

| Point | Done |
|---|---|
| The hook didn't read (the reviewer missed the falling ceiling) | the piece is twice as big, near white, lands at 0.4 s with a cloud and crumbs |
| Push-in long, Vale at the edge | 1.0 s, a smaller move, head and TV both whole |
| Slow to the first line | Don pitches from 1.3 s, under the flick; Vale speaks at 3.2 s |
| Pauses 0.7-0.9 s | about 0.3-0.5 s |
| Ruby's brow | raised brows drawn clear of the hair, the smile goes on 0.2 s before the line |
| Refused | "Finally. A paying guest." (drops the dinner), new subtitles (they are the series' own bubbles), an opening of 0.8 s |

His note (23 Dec, morning): the pause belongs after a question. Ending is now **"Dinner?"** (flat, then a 0.6 s beat: blink, the on-air smile
switches on) **"I'll wear something expensive."** Two bubbles; `ruby_dinner_q.wav` (af_sarah, its pitch raised at the end with pyworld, 205 to 300 Hz,
because the voice says the question falling) and `ruby_wear_something.wav`. Length 11.9 s.

**The last twist (his pick A, 23 Dec):** Vale: **"Who's paying?"** Ruby, still smiling: **"He is."** Click, the smile goes off. Vale alone, crumbs fall
from the ceiling, and the loop's first frame drops the next piece. The Client pays for the dinner at which he is hunted (back to "The one who pays
him."; the season is *On the House*). Refused: "Give him my card." (new hands, binds E03's prop), "Do you like him?" "On air." (gives G2 away early).
Voices `vale_whos_paying.wav` (bm_george .95), `ruby_he_is.wav` (af_sarah 1.0). Length 15.2 s.

Checks: lines heard right in the mix, seam 0, -15.5 LUFS, -1.8 dBTP. Not done: cold viewers, phoneme lips, music.

## Rough cut v3 (23 Dec, midday): it opens on the TV

His ask, from E02 v15: Don's "UptimeZ found me." with "if it found me, it can find you" goes on Vale's TV, and E02's second gag (the studio window
falls) moves to the front. `wom_00_tv_v1.py` makes the TV picture from E02 (branch `uptimez-s2-e02-board`, its keys and `e02_lips`; 7a from the cut
itself), `wom_00_cut_v3.py` the film, 18.9 s.

1. TV, Don close: **"UptimeZ found me."** Wide, the window cracks behind him: **"If it found me, it can find you."** It falls on "you".
2. **Its crash shakes Vale's ceiling:** the plaster lands on his shoulder 0.4 s later. Ruby on TV: "We'll be right back." He flicks it off. Two fake
   places fall apart, and neither owner blinks.
3. The call as in v2. At the end the TV signal breaks, the show is back as if nothing, and the camera moves in to frame 0.

"It", not "they": UptimeZ is a product, and E02 says "It can find your business." The old TV strap "WANT TO BE FOUND?" is out. Voices: `don_uptimez_found_me.wav`
(E02's take 4a), `don_if_it_found_me.wav` (the same voice, new).
E02 keeps its own ending; this one replays it, because it is the same broadcast. If E02's 7a changes, run `wom_00_tv_v1.py` again.
Decision numbers: ours are now D96-D101, because E02 took D94 and D95.
Checks: every line heard right in the mix, seam 0, -16.1 LUFS, -1.9 dBTP. Not done: cold viewers, phoneme lips for Vale and Ruby on the phone, music.

**Vale's answer (his idea, 23 Dec):** Ruby: "Dinner?" Vale has to say it, and it annoys him that she didn't get it herself: a silent stare, the brows
drop, he breathes out, then **A "Obviously."** (proposed) or **B "Yes, Ruby."** (nearest to his "Yes"). The pause after the question is now his stare.
`python3 wom_00_cut_v3.py A|B`, 20.9 / 21.1 s. Voices `vale_obviously.wav`, `vale_yes_ruby.wav` (bm_george .85). Pick open.
Checks for both: every line heard right in the mix, seam 0, about -16 LUFS, peak at most -1.7 dBTP.

**Picked: A "Obviously."** (23 Dec, 12:32). **Camera and face (grill 23 Dec, then his correction):** no dive into the TV: this is Vale's spin-off, so
he stays in the frame while the studio falls. The only zoom goes **in to his face** after the plaster lands and ends on the phone shot's frame. Vale blinks twice
while Don talks (the second one slow, at "it can find you"); after the flick **one corner of his mouth goes up**: that is the idea, and he reaches for the
phone. The same smirk is on him at the end, until the crumbs fall past. 21.4 s; seam 0, -15.9 LUFS, -1.7 dBTP, lines heard right.
**His camera note (12:38):** a slow push from 0:00 to 0:02 toward the screen, Vale's face kept (1080 to 850 px wide: the TV whole, his face under it); it holds,
and the crash throws it back out. The film now ends on the wide, so the loop closes without a move. 21.2 s.
**The wall (his gag, 12:40):** the painted crack is filled in, and Vale's wall cracks only when the studio falls on TV: it starts under the TV and runs down in
0.2 s, then the plaster lands on him. At the end, when the broken signal puts the show back together, the crack closes too (it also makes the loop's seam 0).

## v4, the final polish (23 Dec, his grill: call A, music A, GitHub A)

Two viewers saw v3's stills with no sound (not fully cold: names and part of the brief were in their context). Both read the story, the smirk, "the one who
pays him" and the last line; the funniest for both: the unbothered flick, then "He is."

| Found | Done |
|---|---|
| Two frames of E02's Mom at 1.6 s | the footage starts one frame later |
| "We'll be right back." gone too fast | its strap comes earlier and the zoom waits for it |
| The call slow, 13.2 s of two still shots | 12.1 s; Vale is nearer each time (600, 560, 480 for "Obviously.", 530); Ruby tips her head one way, the other, and straight for the smile |
| The plaster read as paper, crumbs in a row, dust over his face | a lump with a broken edge and grit; uneven crumbs; the dust goes to his right |
| The wall looked whole in the close shots | one branch of the crack reaches them |
| Mouths by loudness | phonemes (`wom_00_lips.py`, `voices00/lips.json`); Ruby's mouths redrawn (`wom_00_ruby_v2.py`) |

Music: only the show's own, through the TV, until the crash. **20.1 s**, 1080x1920, 30 fps; lines heard right in the mix, -16.0 LUFS, -1.9 dBTP, seam 0.
Not checked: people with sound on; truly fresh viewers. Order: `wom_00_ruby_v1.py`, `wom_00_ruby_v2.py`, `wom_00_tv_v1.py`, `wom_00_lips.py`, `wom_00_cut_v4.py A`.

## v5: the pause and the idea (his note, 23 Dec, 13:16)

"It can find you" was lost: the wall fell on "you". Now Don says it to the end (the show's theme stops with him), **one second of silence**, Vale blinks, his eyes
fly open toward the TV and the brow goes up (a soft ting): the idea. **Only then** the big crack and the fall; his face drops back to flat. The smirk after
the flick is the decision. `wom_00_cut_v5.py`, 21.7 s; lines heard right, "it can find you" whole; the silence measures about -57 dB against -15 for the line;
-16.0 LUFS, -1.9 dBTP, seam 0. Build order as in v4, with `wom_00_cut_v5.py A` last.

**Accepted: v5** ("tinka", 23 Dec, 13:19). Covers v1: `cover_wom00_v1.py`, `covers/` (A GET ME THIS CLIENT., B WHO'S PAYING? (proposed), C FOUND YOU.); the pick is open.
**Final (23 Dec, 13:23, "A finalize, need film 1080"):** cover **A v2** (`cover_wom00_v2.py`: warmer wall, bigger title, the TV drawn in and its junk room paler). Master:
`wom_00_master_v1.py`, the frames and sound of v5 with the room, the TV and Vale composed at 2160x3840; 1080x1920, 30 fps, 651 frames, 21.7 s, BT.709, -16.0 LUFS,
-1.9 dBTP, seam 0.08; against v5 no frame under 32.9 dB (sharper lines, nothing moved); every line heard right.
