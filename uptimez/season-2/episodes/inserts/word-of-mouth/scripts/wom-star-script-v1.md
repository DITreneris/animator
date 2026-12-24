# Word of Mouth: "A star for you" · v1 (23 Dec 2026)

Tomas, 17:30: the ad runs for a few seconds, Mr. Vale interrupts: he is editing it; he calls Ruby. His lines: a star for you / who / you'll see / I won't stay in your debt / obviously; then he edits on. Order, the frozen frame, "I'll return the favor." and the ending (10) are proposals. About 31 s. Board: `wom_star_board_v1.py`. No credits.

| # | Picture | Line | s |
|---|---|---|---|
| 1 | the ad, full screen, freezes on Suzan | Vale's ad voice: "Meet Mike Cain. And his lovely wife, Suzan." | 3.3 |
| 2 | wide: it is Vale's screen, the strip of clips under it; click, silence | | 0.9 |
| 3 | Vale, phone | "Ruby. I have a star for you." | 2.0 |
| 4 | Ruby | "Who?" | 0.8 |
| 5 | he looks at Suzan on the screen, a yellow frame closes round her face; the crooked smile | | 0.9 |
| 6 | Vale | "You'll see." | 1.0 |
| 7 | Ruby, the on-air smile | "I'll return the favor." | 1.5 |
| 8 | Vale, annoyed (as in #0's "Dinner?") | "Obviously." | 1.0 |
| 9 | he presses play; we go into the screen; the ad runs on to "Vote for Cain." | as in v5 | 18 |
| 10 | "Please.": his screen again, her tired face; he smiles; back to frame 0 | "Please." | 2 |

Next film: Suzan in Ruby's armchair ("How to Be a Politician's Wife").

**Prop (Tomas, 17:35: "we need an editing machine"):** `wom_edit_machine.py`, for every film where he cuts. Two reels, the strip with the ad's frames, a jog wheel under his hand, a play lever, a red CUT button, a taped corner. Reels turn and the lamp is lit while he cuts; both stop for the call. In 2 he hits CUT (the ad freezes), in 9 he pushes the lever.

## v3 after the outside audit (17:39), proposals until Tomas says yes
Board: `wom_star_board_v3.py`, 12 pictures. **New ending:** 10 "Please.", her tired face, he looks without a smile (0.9 s) · 11 close: his hand presses CUT, a click (0.4 s) · 12 the tired face is gone, the smile of picture 1 is back, he smiles (0.9 s) -> frame 0. He cuts the truth out: the same rule as the red LIVE lamp in Suzan's interview.
Taken: Ruby smiles at the favour (7), "Obviously." calm (8; #0's annoyed one stays in #0), CUT also freezes the ad in 2, turning reels and a blinking lamp, the screen's light on him, a wrist move on the phone, a look at the screen before 3.
Not taken: speech bubbles moved to the lower third (rules-bubbles.md: under the speaker's mouth, clear of the app's buttons).

## Cut v1 (Tomas, 18:17: "darom": the ending, the calm "Obviously.", "I'll return the favor."; Ruby adds that her show goes on air)
`wom_star_cut_v1.py`, 34.3 s, voices `wom_star_voices.py`. New shot after "Obviously.": the ON AIR lamp on her wall lights, a blink, the show's smile snaps on, **"I'm on air."**, she hangs up. In and out of the screen by matched pictures; the last frames run into frame 0. Not heard by a person yet.

## v4 board (Tomas, 24 Dec 07:18: more dynamics; five points, "ok")
`wom_star_board_v4.py`, 17 pictures, about 23 s instead of 34.3. Measured in v1: the call (4.3-13.3 s) had almost no motion, the ad filled 17 s of 34.
1. The ad is the final v8, run fast, at normal speed only on the hand, the fire, the water and "Vote for Cain.". 2. The call is a split screen: Ruby above, Suzan's smile looping on his screen, Vale below; one talks, the other reacts. 3. Before the call he turns the jog wheel and she smiles back and forth; Ruby puts on her lipstick while he talks (`ruby_lipstick.py`), the lamp lights and the show's smile snaps on. During the call the machine loops by itself: his free hand is on the far side of the table. No lipstick across the cheek here: that joke belongs to "Be My Guest". 4. "Please." -> CUT close -> the piece of film with her tired face drops -> the smile again. 5. On the blow the bulb swings, dust runs out of the crack, the camera jolts.
The first line stands in two bubbles, "Ruby." and "I have a star for you.": one row each fits above the description zone. The film waits for his "tinka" on the board.

## v5 board after the outside audit (24 Dec 07:27), waits for Tomas's word
`wom_star_board_v5.py` + `wom_star_ad_panels.py`, 21 pictures. Taken: no third picture in the call, one fixed line at y 806 (192-806 and 806-1440 are free of the apps, so both get the same height), Ruby's and Vale's heads in one scale (his face stays about a sixth narrower, or his bubble falls under the description), every bubble right under its speaker's chin, no progress bar, one campaign frame for the four fast shots, a push through the screen at the end. He picks Suzan with the yellow frame BEFORE the call, so "a star" is known without her picture in it.
Not taken: a new slogan in each ad shot (he burns and it still reads HE SAYS YES.: the same line is the joke); more in the blue under the slogan (y > 1440 is under the app's description); the last push goes to Mike, not to Suzan, because the film's frame 0 is Mike.

## Cut v2 (24 Dec, after Tomas's "Tinka" on board v5 at 07:36)
`wom_star_ad_seq.py` (the ad's frames and sound, v8) + `wom_star_cut_v2.py`, 27.8 s (v1: 34.3). Voices as in v1. -15.5 LUFS, peak -1.7 dB, last frame = frame 0. Whisper hears every line except "You'll see.", "Who?", "for you" and "Please.", which it gets wrong. Not heard by a person yet, no cold mute test.
In the campaign frame the hand scene has no caption: the slogan's YES. jumps with his voice instead.

## Final and covers (Tomas, 24 Dec 08:30: "daryk galutini 1080 /cover")
Final 1080x1920, 27.8 s, 833 frames, BT.709, -15.5 LUFS, peak -1.7 dB: cut v2 in higher quality, nothing changed. `cover_star_v1.py`: A "A STAR FOR YOU." (recommended), B "JUST SMILE.", C "WHO?"; his pick open.
