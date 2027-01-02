# Season 2: one card per film, from idea to merge

For every season 2 short: episode, insert, *Word of Mouth*, *Ruby TV*, *DJ Jay*. This card orders the work and points; the linked page has the rule. Paths are from the repo root. **L** = lesson in `docs/lessons.md`. **Canon** = a fresh checkout of DITreneris/uptimez `main`, not our copy.

**How each stage runs**
- One stage, one thing to look at, his word, then the next stage. "Tinka" is for the thing he was shown: if two are open, ask which (L313.10).
- His question gets an answer and no work. Before a change, one line: "Keičiu: X. Visa kita lieka." (canon `docs/rules-work-order.md` 1, 2)
- His notes live on one open list. A version that leaves one undone says so. A round's notes are fixed together and rendered once, not one render per note (L343.2).
- Every picture, cover or file named in a reply is sent in that reply (L343.6).
- A failed gate stops the send. A passed gate is not a reason to send: look at the whole frame, full size and 270 px (work order 4, 5).
- Two failed tries at one spot: stop, say so, show other routes with pictures (work order 7).
- Budgets: script 4, board 3, motion test 3, film from the rough cut 5, outside reviews 2. Over budget needs a written reason first (`uptimez/series/production-process-v2.md`, rule 5).

**Start of every session:** `git fetch origin` (L315.10) · `fc-list | grep -i -e lilita -e inter` (a missing font is a stop, L296) · `python3 tools/canon_sync.py --behind <canon>` (exit 1: read the canon's hands page, not our copy; for bubbles our `docs/rules-bubbles.md` is the newer one).

## The numbers (never searched on the web, L315.2)

| What | Number at 1080×1920 (540×960) | Source |
|---|---|---|
| Text box | x 36–1044, y from 192 (18–522, 96) | `SAFE`, `uptimez/src/speech_gate.py` |
| Bottom zone: no caption, bubble, face or story prop | y > 1440 (720). `SAFE` itself ends at 1640 (820): use 1440 | `uptimez/CLAUDE.md` G3 |
| Button rail: the same | x > 940, y 760–1720 (470, 380–860) | `RAIL`, `speech_gate.py` |
| Bubble | Lilita 30, robot bold mono 26, row up to 300, 3 rows at most (2 in `below`), tail 10–20: all in 540 units | `speech.series_look()`, `docs/rules-bubbles.md` |
| Ruby TV caption | Inter bold 52, foot at y 1436, cream card, red bar | `uptimez/season-2/runway/reusable/live-captions/` |
| LIVE strap inside an episode | Inter bold 44, 2 rows at most, foot at y 1440 or higher, name first unless the host speaks | `docs/rules-bubbles.md`, `strap` |
| Drawn mouth | a gap under the nose in every frame (7–13 px of 2048), never on it | `docs/rules-lipsync.md` 1b, L324.1 |
| Reading time | a word cut to a picture 0.45 s; a silent callback 0.7 s | L313.8, L310.5 |
| Standing picture | over 0.5 s is measured; it stays only if the pause is the joke | L314.6 |
| File | 1080×1920, 30 fps, BT.709, native 1080 (no upscale) | `uptimez/CLAUDE.md` G5 |
| Loudness | −14 to −16 LUFS, true peak −1 dBTP or lower, on the final AAC | the same |
| Mix | music 10–14 dB under voices; an effect 6 dB or more over the music; no 100 ms under −60 dB | `docs/rules-sound.md` 1, 4, 6 |
| Cover | feed 120×213; grid crop y 240–1680; free of the top 240 and bottom 250 px; headline 2–4 words | `docs/rules-covers.md` 0, 2 |
| Orders | Gemini: 2 pictures a request, hands: one work frame, one pose. Runway: 2 files | Tomas, 20–24 Dec; L304 |

## 1. Idea
**In:** his idea, `uptimez/STORYLINE.md`, `uptimez/season-2/secrets-ledger-v1.md`. **Shown:** one page: whose want against whose, the 0:01 joke, the ending, five protected things. **Opens next:** his pick on each open decision.
- The first joke lands by 0:01, physical, readable without sound (G0, L141).
- **What later films already show is true here too:** grep the season's later scripts and released films for this film's places and people, and list it (Word of Mouth showed the FIND sticker on Flora's door; E06 got it on its last day, L343.4).
- Nothing rests on sound; the kind of loop is named now (`docs/rules-loops.md` 2, 0). The films before and after are checked on their own branches (E05 process 5: `uptimez/season-2/episodes/05-mentioned/e05-mentioned-process-v1.md`).

## 2. Look for reusables
**In:** the idea's list of rooms, people, props, moves. **Shown:** a table: need, file found, or "not found, looked in …". **Opens next:** his yes to anything new.
- Look in this order: `uptimez/season-2/runway/reusable/README.md`, his uploads and takes, canon `CANON.md`, canon `docs/gags-library-v1.md`, `docs/cast-pose-library-v1.md`, `docs/don-faces-library-v2.md`, canon `docs/reuse-*.md`, the open pull requests of both repos (`gh pr list`, L338.13), `uptimez/season-2/voice-bank/`, `uptimez/season-2/music-bank/`.
- Open the last film as built, not its plan or an imported module (L251). Trace what it really calls (L315.1).
- Before "it does not exist": read the drop lists and ledgers too (L302.4).
- New prop, or a known one in a new state: its own sheet with a silhouette first.

## 3. Script
**In:** picks, reusables. **Shown:** shots with times, lines and actions, the protect list, the hand jobs, the mute questions. **Opens next:** his "tinka" on the words. A line he did not pick is not recorded (L265).
- Read all lines aloud as one text (L313.5). No one-word lines alone: short lines with pauses (Tomas, 24 Dec).
- Everyone who enters has a cause the viewer has seen (E05 process 5); passing time is shown (L311.4).
- Who must see what, and who must not (L306). Both speakers are in the frame (L266).
- Each shot is named LIVE (captions) or VIDEO (bubbles), never both (L303).
- Every hand of every shot has a row in canon `docs/rules-hands-and-phones.md`.
- **Every shot names where its motion comes from:** a green clip (his or Runway, priced now), a rig, or a still that is allowed to stay still. A film of single paintings with a mouth added is a slide show, and no later swing, breath or face swap fixes it (L343.1, L342.5).
- **A prop table:** each story prop and its state in every shot (cut, held, on the floor, stained), written now and checked at every board and cut (L343.3).
- **The cover's picture is chosen now:** which key, which figures, what overlaps them; in a film with no rigs the cover can only be cut from its keys (L343.6).

## 4. Board stills
**In:** the script, the set's own page. **Shown:** one still per shot, full size and a 270 px sheet, with the work-order 4 checklist. **Opens next:** "tinka" on the stills. No video before it.
- Hands come from the Gemini libraries, not code (Tomas, 22 Dec; `uptimez/HANDS.md` step 0). Gemini gets our frame with the rig's hands drawn in it, never bare wrists (L304, L308).
- Cut the hand and what it holds as one piece (L314.1); check each cut-out on magenta (L313.1). When a figure moves alone, look at every edge another one covered (L315.5).
- People in one frame are sized by their heads (L313.4). Big on a phone, no crowded quarter beside an empty rest.
- Bubble: name its place in `docs/rules-bubbles.md`, draw with `speech.draw`, crop the tail joint. Caption: call `rtvcap.cap`, never draw one; one row under a close face, off the chin (L315.3).
- **Run, in the film's code:** `speech_gate.check(...)` on the pixels (bubbles); `zonegate.check([(name, box), ...])` on every text box; `canon_picture.check(...)` (coded hands only); `set_gate` (front-desk set props and rigs).

## 5. Voices
**In:** approved words. **Shown:** the takes alone. Then the **talking board**: stills cut to the takes, with sound, for two or three people (a fixed stop for every film, Tomas, 29 Nov). **Opens next:** he picks the take.
- Ask `voice_bank.get(who, text)` and the character's last film before voicing.
- His own recordings are never cut or spliced; only silence at the ends goes.
- Voices are dry; an effect only on the robot, seen as its source (`uptimez/CLAUDE.md`, "Look and voices").
- Real lengths replace the estimates (L310.11). Each take is checked alone and in the mix; listen for a voiced tail after a stop (L310.6).

## 6. Rough cut
**In:** stills, takes. **Shown:** first a 540 motion test of the hardest move, then the whole film at 540 with sound. **Opens next:** "render", "proceed" or "darom", then his notes.
- Every shot moves inside: in-between takes, cut in mid-action. Held stills in a row are "a presentation" (Tomas, 27 Dec).
- Pose to pose, then a hold. No sway, no hand-held camera on people, no 50 % blends (`docs/rules-motion.md` 7, L309).
- One body move per spoken shot, by the whole figure (`docs/rules-motion.md` 5c). A new face on each beat, painted heads too (L315.7).
- A table of all lines with the function that moves each mouth, the robot included; no empty cell (L311.3).
- First and last drawing of every shot on one sheet; a time grid misses leftovers (L310.1, 2).
- Runway: he approves the key frame and the exact price first; ask it with the take's own arguments (L312.7).
- **Run first, on the first draft:** `python3 tools/motion_gate.py FILM.mp4 --cuts shots.json`, its M4 table: how much of every shot is acting, how much only a wriggle, where a pose jumps. **While M4 fails, the final 1080 is not offered** (Tomas, 28 Dec, L323). Send its worst shots with the draft.
- **Run:** `python3 tools/motion_gate.py FILM.mp4 --voice t0,t1,x,y,w,h` (even box sizes; it assumes 30 fps; at 12–15 drawings a second its 60 % mouth limit cannot be met: draw the spoken parts at 30, L326; L303, L311.7).
- Before each send, read the film page's own list of known faults: each is mended or named to him (L324.8).
- **Mute test:** people who have not seen it, no sound, open question first; 4 of 5 beats. Agents who saw project notes are a weak pass: say so.

## 7. Polish round
**In:** his list, one outside review as OK / partial / fail / disagree. **Shown:** only the changed stills. **Opens next:** his word to render, once per round (L302.5).
- Search the film for every instance of the fault, not only the one he named (L311.2, L314.1).
- Do not grow, restage or restyle anything else. Do not delete finished shots: fix and integrate; cut ones go to reusables with a note.
- A reviewer's number is measured first (L315.9). A point that undoes his pick is refused with the reason (L310.12). Untouched shots stay identical (L309).

## 8. Final
**In:** the approved cut. **Shown:** the 1080 file and what was not checked. **Opens next:** "tinka" on the film.
- Text, faces and story props are out of the zones on every frame, not a sample (L292, L313.9).
- One shot changes after the final: draw it, then `python3 tools/splice_shot.py FILM.mp4 OUT.mp4 --from F0 --to F1 --shot NEW.mp4`. The rest of the film is not encoded again (L336.8).
- The seam is a story beat, with sound running through it (L313.7). A hard-cut loop is judged by eye. Every line is recognised in the final mix (L314.5).
- **Run:** `python3 tools/loop_gate.py FILM.mp4 --bpm B --beats 4 --bars N` (needs cv2, ffmpeg; the default is 3 beats); `motion_gate.py` again; `uptimez/src/qa_ob_speech.py FILM.mp4 timing.json` (from `uptimez/src`; needs sherpa-onnx, its model, and a timing file with `shots[].line`); the film's own `gate.py`, as `uptimez/season-2/ruby-tv/05-alpha/film/gate.py`.

## 9. Cover
**In:** the final film and the series' earlier covers side by side. **Shown:** three different ideas, then the pick improved, with a checks sheet. **Opens next:** he picks a letter.
- One emotion, one conflict, one object. Not a film frame. Warm: green is not the biggest mass (`docs/rules-covers.md` 0, L299).
- The headline is checked against the script and does not repeat the icon (rules-covers 1.5, 1.10).
- Brand once and small; no bands, no labels. After a closer camera, look for straight cuts through a figure (L312.6).
- **Run:** no shared script. Start from the last cover of the same series; make 120×213 and the grid crop.

## 10. Release text
**In:** the film's spoken lines and visible events, listed. **Shown:** title, description, pinned comment, TikTok line in `<film>-release.md`. **Opens next:** his "tinka".
- Only what this film says or shows; a joke cut or moved leaves the texts and the cover too (L314.4).
- No episode number in the title. No `#shorts`; `#AIcomedy` only if it is about AI (Tomas, 26 Dec).
- Model: `uptimez/season-2/ruby-tv/05-alpha/alpha-release.md`.

## 11. Lessons and reusables
**In:** what Tomas found that no gate found. **Shown:** the list of parts worth keeping. **Opens next:** his yes to each reusable.
- A lesson says what went wrong and the check that would have caught it. Take its number from `origin/main` on the merge day: branches have reused numbers.
- A reusable is a folder, a README and a row on the shelf page; anything the whole series needs goes to canon as `docs/reuse-<film>-v1.md`. Kept takes go to the voice bank. Hand rows change in canon only.

## 12. Push
**His word:** "commit", "push". Commit and push first, check after, no new render (L314.8).
- One branch per film, `uptimez-s2-<film>`, holding the code from the first day; no scratch paths.
- No `.mp4`, never `git add -f`. The build script runs from a clean checkout; sources that are not in git are listed in the README.

## 13. Merge
**His word:** "suliek". "Close the pull request" means merge it too.
- Fetch main; take its canon files when its pin contains yours, then compare every frame (L295).
- The whole film is drawn once in one process (L312.10). A shared file that changed: the closed films redraw identically (L312.8).
- **Run:** `python3 tools/canon_sync.py`. Then update the film's row in its series README.

## Stop signs
1. No redraw, restaging or new design he did not ask for; no second hand over a rig's hand; no crossed or broken elbow.
2. No hand, face, prop, room, logo or caption invented where the repo has one.
3. No video while its stills are waiting. No still that a gate fails.
4. No sway to cure a frozen shot. No slide show of held stills: a shot whose motion source is missing goes back to stage 3 (L343.1).
5. No bubble or caption on a face, and no change of how a character's lines are shown without asking.
6. No approved film reopened for a newer rule; only a fault he sees himself reopens it (`uptimez/CLAUDE.md`).
7. No credits spent, no commit, push or merge without his word for that one thing.
8. No web search for zones, captions or sizes. No "it does not exist" before stage 2 is done.
