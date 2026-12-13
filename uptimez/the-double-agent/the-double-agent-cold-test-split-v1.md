# The Double Agent split: cold test, 15b v1 (8 Dec)

`da_15b_v1.mp4`, 37.07 s, -14.2 LUFS, peak -1.3 dBFS. Three fresh viewers who never saw 15a. They got the whole film
at 3 fps plus 0-2 s at 7.5 fps, and the generic retelling prompt. Targeted questions: why he stops in the first 2 s,
whose the yellow mug is, does the woman decide anything, and the loop.

Speech inside the final mix (Whisper, three windows each): "I'm not fine." 3/3, "File a complaint." 3/3, "With who?"
2/3 ("With ho"), "Good. Keep spying on me." 3/3.

| Question | Intended | A | B | C | Verdict |
|---|---|---|---|---|---|
| 0-2 s: what happens, why he stops there | the robot yanks, he skids on the last clip, stops dead at his own line, the throne rolls on | "the chair and the robot's rod stop him", unclear | "the robot's arm or the chair blocks him", unclear | "held by the reel at his feet?", unclear | **NOT read 0/3**: the slide is seen, the line as the reason is not |
| Whose situation | Don's | Don's, shut out | Don's, shut out | Don's, shut out | 3/3 |
| Pam decides | the mask, the medal back, taking the mug | yes: the star, the mask, joins the meeting | yes: the star, the mask, serves the mug | yes: the star at 16.7 s, the mask, joins | 3/3 |
| The yellow mug | hers: she takes it from Father | "she hands it to the man in red", his | same, his | same, his | **NOT read 0/3: read backwards (she serves him)** |
| The loop | end = frame 0 | yes | yes | yes | 3/3 |

Shared misreads (staging, not viewers):
- **The 7.3 insert reads as serving in 15b alone (3/3).** In v21 (v17 test) the same insert read as taking 3/3. The
  difference: 15b never shows the mug as hers. 6.6b, the new insert, shows it by Father's hand first, so the insert reads
  as her giving it to him.
- **The opening slip (3/3):** the clip under the shoe and the beep at the line are too small. The red beep marks read as
  "vibration" or "a brake", and the robot's red-knobbed arm reads as a stopper rod.
- The star is followed but read in different ways (who gives it to whom), 2/3.
- The teal woman (Mom) at 5.4 is unexplained and never returns (in 15b alone), 2/3.

# 15a v1 (8 Dec)

`da_15a_v1.mp4`, 43.50 s, -15.9 LUFS, peak -1.6 dBFS. Three fresh viewers, the whole film at 3 fps, mute.

Speech inside the final mix (Whisper, three windows): "Forget them." 3/3, "Who's this?" 3/3, "I want you to spy on me."
3/3, "That's what I said." 3/3, "That's for them!" 3/3, "I'm fine." 3/3, "For you?" 2/3, "Four cents each." 2/3,
**"An expense." 0/3** ("on X-Men"; Tomas kept the take: the meaning holds).

| Question | Intended | A | B | C | Verdict |
|---|---|---|---|---|---|
| Whose situation | Don's | Don's | Don's | Don's | 3/3 |
| 2.4: the gift | Don gives Pam a new mug (recruiting her, verbal) | "hands her his mug to fill" | same | same | **gift NOT read 0/3**: the bow reads as "his mug"; the recruiting is only in the line (mute test) |
| 2.4: why the blue mug falls | she startles at "spy on me" | "vanishes" | "bumped aside" | "startled?" | seen 2/3, the cause 1/3 (it needs the line) |
| 3.4: who Mom is, why she blocks | his mother, his own rule | gatekeeper or mother | mother (the WORLD'S BEST MOM mug) | gatekeeper or mother | weak, 1/3 sure |
| The mug's path | his gift -> taken by the hand -> on Father's table | the grey man | the grey man | the grey man | 3/3 |
| The loop | 5.2e heel on the roll -> 1.1 | yes | yes | yes, "loosely" | 3/3 |

Shared misreads: the giant red legs at 2-4 s (whose: 2/3 unsure), the paperclip spill (no meaning, 3/3), 3.1's cup
held up upside down (read as dumping or drinking, 3/3), the crown on the reflection (fantasy, fine).
The mute test can't tell: the jokes that live in the lines (spy on me, An expense, That's for THEM, I'm fine).
That is for the test with people.

# v2 (8 Dec, after the fix plan: PAM on the mug, the slip insert 0.1b, "Mom! That's for THEM!")

15a v2 43.93 s, -15.9 LUFS, peak -1.7 dBFS; 15b v2 37.33 s, -14.4 LUFS, peak -1.8 dBFS. Hand gate: PASS on every new
and redrawn shot (2.2 is S8's locked layers, ungated as in v21). The gate's log had been flooded by a camera rendered
inside every frame (`dict.setdefault` evaluates its default): fixed by setting the cameras once; a frame now takes
0.03 s, not 10 s. "Mom! That's for them!" heard 3/3 in the mix.

| Question | v1 | v2 A | v2 B | v2 C | v2 |
|---|---|---|---|---|---|
| 15a: the mug is Pam's | 0/3 | yes (PAM) | yes | yes | **3/3** |
| 15a: 2.4 is a gift | 0/3 | "his mug, a chore" | "a gift, or hers given back" | "plays like a gift" | 1-2/3 (the label is too small at 2.4) |
| 15a: who Mom is | 1/3 | mother or boss | mother? (the MOM sign) | mother or boss | mute: no change (the fix is the line) |
| 15b: why he stops (0-2 s) | 0/3 | "the line's end, his limit" | "a boundary he can't cross" | "a limit marker", unsure | **2/3 partly** |
| 15b: the mug is Pam's | 0/3 | yes (PAM) | yes | yes | **3/3** |
| 15b: which way it goes in 7.3 | backwards 3/3 | to him | to him | lost track | **still read as her giving it, 2/3** |
| 15b: Pam decides | 3/3 | yes | yes | yes | 3/3 |
| Loops | 3/3 | 15a 2/3 ("abrupt" wide after the close), 15b 3/3 | | | |

# v3 (8 Dec, "tvarkom ir poliruojam": 7.3's insert as a tug, a 0.5 s gift close inside 2.4)

7.3's insert (15b only, `da_split.s73_insert_tug`): his hand alone holds the mug first, her open hand comes in, the two
tug, she wins and it flies out to her side with speed lines; his hand is left open. 2.4 (15a): 0.45-0.95 s is a close
of Don holding out the bowed PAM mug (`ins_gift`), his line running on over it. Hand gate PASS on both; 15a -15.9 LUFS,
15b -14.4 LUFS, peaks -1.7 / -1.8 dBFS. Three fresh viewers each, plus 7.5 fps strips of the two changed moments.

| Question | v1 | v2 | v3 A | v3 B | v3 C | v3 |
|---|---|---|---|---|---|---|
| 15a: 2.4 is a gift to her | 0/3 | 1-2/3 | gift (name, bow, his grin) | gift (name, bow, the insert) | gift ("hero close-up") | **3/3** |
| 15a: why the blue mug breaks | 1/3 | - | surprise | startled | surprise, drops it | **3/3** |
| 15a: the mug's path | 3/3 | 3/3 | to the grey man | same | same | 3/3 |
| 15b: she takes it back from him | backwards 3/3 | backwards 2/3 | taking back | taking back | taking back | **3/3** |
| 15b: why he stops (0-2 s) | 0/3 | 2/3 | a line he can't cross | a boundary | a boundary | 3/3 (why the line exists: needs 15a or the sound) |
| Loops | | | 15a: "abrupt" 2/3; 15b 3/3 | | | |

Still unclear, all carried over unchanged from v21's shots: the star badge's hand-offs (15b, 3/3), the teal woman
(mute; the fix is the line "Mom!"), the giant red legs and the paperclip spill (15a).
