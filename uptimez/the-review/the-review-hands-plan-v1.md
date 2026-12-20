# Approved. (E16): the hands plan v1, step by step (19 Dec)

Tomas: "peržiūrėk ir tvarkom žingsnis po žingsnio, paruošk planą .md, kad galėtume žiūrėti".
Source: `the-review-audit-v1.md` (19 Dec) + what *Coming to the Meeting* (ledger rows 19–256) and *The Big Bang*
(ledger rows 16–82, lesson 300) taught about Gemini hands. One step at a time; each step ends on Tomas's word.
Status marks: `[ ]` open · `[~]` in work · `[x]` done (with the date and his word).

---

## Rules this plan keeps (from the two films, with their source)

1. **The canon first, the current one.** animator's `canon.lock` must be on uptimez main before any hand work
   (Big Bang ledger 61: the Gemini rows had not reached animator, the keys came out "ne pagal kanoną").
2. **Two ways in:**
   - **Rest hands = one cut-out per rig pose**, laid in the rig's own coordinates (`ctm_big_hands`): cut against the
     same work frame drawn **without** the rig's hands (`no_hands()`), so no old hand shows. Valid only for the pose
     it was painted on (CTM ledger 44).
   - **Action hands = a Gemini paint on that shot's own work frame**: aligned (ORB, ≤ 0.3 px), only the box Gemini
     changed is taken, **with the prop the hand touches** (5.4 lesson); the head stays from our render (faces, lips);
     anything Gemini moved or added is put back (the ring, the earpiece, an extra arm: CTM 205, 246; BB 61).
3. **Work frames are drawn through the canon** (`canon_enforce.setup()`), never silhouette rigs (BB 60).
4. **Old hands out before new hands in** (CTM 213: "palms doubled").
5. **One prop, one hold, all shots or none** (lesson 293). A library cell is a reference, the paint is on our frame
   (rules page, "Look before you draw").
6. **Night**: E16's paints go on the night-graded still, pasted after the grade, so nothing is graded twice
   (E16 2.5/6.8 method, `rv_board4_patch.py`). Cut-outs laid in the rig must get the same night grade: tested once
   first (step 4).
7. **Motion** (decided per shot later, step 10): a clean plate and a small turn (CTM 0.1, 3.5); held Gemini keys cut
   between (CTM J1, J6, 3.1); Runway from our first and last frame with the painted hands (BB v3); reflex and timing
   gags in code (lesson 300). No turning of a cut arm about the elbow (CTM J3: "išsukta ranka").
8. **Gates know the pasted hands** (CTM 44: the job lists drop them); a gate fault is a stop.
9. Prompts for Gemini are self-contained, one named file attached, never "the first image".
10. Before every change: `Keičiu: X. Visa kita lieka.` Ledger row first. Two failed tries: stop, options with
    pictures. Stills before video. Commit after "tinka"; push when Tomas says.

---

## The steps

| # | Status | Step | What exactly | Reuses | Pass | Stop |
|---|---|---|---|---|---|---|
| 0 | `[x]` 19 Dec | **Canon up to date** | merge animator branch `uptimez-hands-canon-visible` (cd4e11f: rules page with the Gemini rows, `canon_sync --behind`, HANDS.md step 0, lock to uptimez main); then `canon_sync` = pass and `--behind` = 0 | that branch, `tools/canon_sync.py` | board v4 stills rebuild md5-identical (no drawing changes) | **"suliek"** |
| 1 | `[x]` 19 Dec | **Branch** | `uptimez-the-review` recreated from main; `the-review-audit-v1.md` and this plan committed; ledger rows for 19 Dec | — | — | "commit" |
| 2 | `[x]` 19 Dec | **Hand-jobs table v2** | `the-review-hand-jobs-v2.md`: every hand of script v9: shot, who, side, rig pose, job / canon row, source now (coded / Gemini), target source (cut-out / paint / coded canon), hold group, motion (to fill at step 10) | hand-jobs v1, `qa_ob_hand_size.py rv` | every hand in the 45 shots listed once | Tomas reads |
| 3 | `[x]` 19 Dec | **Gate faults** | 2.1, 2.3: Sofía's clipboard hand missing (`sofia_da.CANON_HANDS_V5` skip); 2.5, 6.8: the job list told about the Gemini patch | `rv_board4_patch.py`, CTM's job-list drop | hand gate 0 on all 71 stills; stills at full size and 270 | "tinka" |
| 4 | `[x]` 19 Dec | **Night test of a cut-out** | one still: Sofía in 5.1 with `sofia_hands` (same rig `sofia_da`, pose `stand`; E16's black CEO suit: the cut-out's cuff to check) through `ctm_big_hands` (opt-in for E16), under the E16 night grade; before/after. *Changed 19 Dec (step 2): the Client cannot be the test: E16 draws him with `client_ps` (work clothes), `client_hands` was cut on `client_ob` (meeting outfit)* | `ctm_big_hands.install()` | the cut-out's skin and outline match the night cast at 540 and 270 | "tinka" or the fix |
| 5 | `[x]` 19 Dec | **Existing cut-outs where they fit** | Sofía 5.1, 6.3a (`sofia_hands`, red manicure; the jewelry one set). The Client 3.2, 3.7a moved to step 7 (a new paint on his E16 rig) | step 4's method | gates 0; sheet before/after | "tinka" |
| 6 | `[ ]` | **S2 and the length** | Tomas runs talking board v3b with 2–3 people (questions v3); the cut list; script v10 if cut. From here only surviving shots get hands | `rv_talkboard2.py`, `rv_scenes9.py` | answers written to the register | **S2** |
| 7 | `[~]` work frames ready, waits for the paints | **Father and the Client at rest, per pose** | the Client 3.2, 3.7a: one paint on `client_ps` at his E16 pose (CR-stand). Father: list his rig poses in the surviving shots (standing `quiet`; seated on the folding chair); per pose: a night work frame without hands + a guide frame with canon hands, a prompt from his library D cell, his ring on the left hand → Tomas paints → cut-out → `ctm_big_hands`-style opt-in `FATHER` | `ctm_big_hands`, `father_gemini/library_v1` D, `father_hands_prompt.txt` | gates 0; every shot of that pose at once | per pose "tinka" |
| 7b | `[~]` work frames ready, waits for the paints | **Don at rest, per pose** (added 19 Dec, Tomas: "Don ir DAD rankas taip pat reikės tvarkyti") | from his library (`don_gemini/library_v1` D, E) on E16's own frames, cut against the frame without hands: **DR-sleep** across the throne (1.1a, 1.1c, 7.1b0–b2, 7.2: the loop seam, 7.2 = 1.1a must stay one drawing) · **DR-floor** on his back (1.1b1, 1.1b2, 1.4a, 1.4b, 2.1, 1.2's free hand) · **DR-stand** per arm pose (3.2, 3.4a, 3.7a–c, 4.2b a, 5.8b, 5.9, 6.1–6.6, 7.1a) | `ctm_big_hands` method, `rv_gemini_hands` | gates 0 | per pose "tinka" |
| 8 | `[ ]` | **Action holds, per group** | a paint on the first shot's frame, the prop with the hand, then every shot of the group: **G1** the ticket cord pinch (1.7h, 1.7a, 1.7b, 6.10a) · **G2** the palm "no" (2.1, 2.3) · **G3** the invoice taken in the fingertips (5.3) · **G4** the point that stops apart (6.2, library D6; **K2 unlocked for this hand**, Tomas 19 Dec: the paint goes on K2 v7 → K2 v8, and 7.2/1.1a are not K2) · **G5** the folded chair carried, and the report (1.4a, 1.4b, 6.10b) · **G6** Sofía seated with the clipboard (2.1, 2.3) · **G7** Sofía's insert, the HR card unclipped (2.5i, card and hand one piece) · **Don:** **D1** fists on hips (6.7, 6.7b, 6.9, 6.10b) · **D2** palms up, looking at his own hands (4.2b b) · **D3** the press and the hover, one gesture (3.4b insert, 6.5, 6.6) · **D4** palms on things (5.2 stepping back; 5.10 on the throne's edge, now read as a fist) · **D5** the report's tail held (7.1a1, 7.1a2) · **1.2** his fist round the mug is Tomas's lock (14 Dec: "jau gerai laikė, kam griauti?"): asked before it is touched | CTM/BB patch tools, `rv_board4_patch.py`, the libraries | gates 0; seams at 3x; full size and 270 | per group "tinka" |
| 9 | `[ ]` | **Gates and canon rows** | the hand gate knows every cut-out and paint; the size gate measures the Client (H13); a row per new hold in uptimez (as PR #54), then `canon_sync --pull` | `da_hand_gate`, `qa_ob_hand_size.py` | gate 0 on all surviving stills; uptimez PR | "suliek" |
| 10 | `[ ]` | **Motion per moving hand** | a table: shot → clean plate + small turn / held Gemini keys / Runway (first + last frame) / code; then animation by risk (process §2 P5) | CTM `ctm_motion.py`, BB `bb_runway3.py`, skill `runway-shot-from-canon` | Tomas picks per shot | table "tinka" |

Open alongside (report only, not in these steps unless Tomas says): 5.10 Don's palm on the edge reads as a fist;
Don and Pam stay on coded canon hands; the E15 blocker on animation; INDEX row 16 out of date.

---

## Log

| Date | Step | What happened | Tomas |
|---|---|---|---|
| 19 Dec | — | audit v1; this plan v1 | "tvarkom žingsnis po žingsnio" |
| 19 Dec | 0 | `uptimez-hands-canon-visible` (cd4e11f) cherry-picked onto `uptimez-the-review` (new from main f26abf0): canon.lock e9640da → da929a9 (uptimez main); `canon_sync` pass, `--behind` up to date; the hand code byte-equal (only the rules page +4 lines); 71 board v4 stills rebuilt: **71/71 md5 identical**; gate faults unchanged (2.1, 2.3, 2.5, 6.8: step 3). Local, not pushed | "proceed lapas po lapo" |
| 19 Dec | 1 | branch `uptimez-the-review` (local); audit v1 + this plan + ledger rows committed (f21e5ef) | "proceed lapas po lapo" |
| 19 Dec | 2 | `the-review-hand-jobs-v2.md` generated from the shots' declared job lists: 173 hands in 56 stills; Gemini today 16; to do with Gemini 53 (Father 40, Client 4, Sofía 9) in 12 groups; Don and Pam 104 coded canon (stay). Found: E16's Client is `client_ps`, so `client_hands` (cut on `client_ob`) does not fit: steps 4, 5, 7 changed. Father's standing rest is pose-bound: his distinct arm poses are counted at step 7. 6.2 is the locked K2: G4 needs Tomas to unlock it | waits |
| 19 Dec | 2–3 | Tomas: "atrakinam taisom". Step 2 accepted. Step 3: cause found by drawing 2.1 with and without the 15 Dec skip (identical): in 2.1 and 2.3 **both** of Sofía's hands sit under the throne's seat cut (`rv_layouts.sofia_in_throne` clips the rig at the seat) since board v4 act II; the gate used to count the rig's hidden hand; after 15 Dec (one hand per wrist) it no longer does. The clipboard rests on her forearm with no hand seen: that is group G6, not a gate matter. Job lists now say what is coded: 2.1, 2.3 `sofia: -, quiet`; 2.5, 6.8 `sofia: -, -` (the Gemini patch, as CTM's "gemini"). Drawing untouched: **71/71 md5 identical, hand gate 0 faults**. K2 unlocked for G4 only | "atrakinam taisom" |
| 19 Dec | 4 | test (not in the film code): `ctm_big_hands` `sofia` cut-out (both hands, S2) laid on `sofia_da` pose `stand` in 5.1 and 6.3a (rig hands off by `no_hands()`, pasted in her rig's coordinates before the night grade). Lands on her wrists; red nails, natural finger lengths; the gold bead bracelet (rig) stays above the hand; no CTM background between the fingers; the night grade takes it like her face. Seen at 6x: a faint lighter line at the wrist join. Job lists for 5.1/6.3a to change with step 5 | waits |
| 19 Dec | 4–5 | Tomas "tinka" on step 4; "Don ir DAD rankas taip pat reikės tvarkyti" → Don added (step 7b, groups D1–D5; 1.2 his lock, asked first). Step 5: `src/rv_gemini_hands.py` (new; opt-in `SOFIA_STAND`, set by rv_board4): Sofía in pose "stand" = the `ctm_big_hands` "sofia" cut-out, rig hands off; job lists 5.1 and 6.3a `sofia: -, -`. Rebuilt: only 5.1 and 6.3a changed, both byte-equal to the approved test; 69/71 identical; hand gate 0 | "tinka" |
| 19 Dec | 7, 7b | Tomas "proceed". The rig poses counted from the board (the last call of each rig per shot): Father 10 (7 standing, 3 seated), the Client 1, Don 10 (1.2 is his lock: not counted). One paint per pose covers both hands, action holds included (F3 = G1 the cord, FS1 = G2 the palm, FS3 = G3 the invoice, F1/F2/F6 = G5 the chair; Don D1, D2, D4, D5). `src/rv_gemini_work.py` (new): 21 work frames in `gemini_hands/` (the pose's first shot as on board v4, camera pushed in on the person, 2x), 21 self-contained prompts (Father's and the Client's from their uptimez prompts, Don's from his sheet D prompt, E16's night and clothes), `poses.json`, `index.md` (order by shots carried: D-stand 11, D-sleep 7, F5 4, D-fists 4, F3 3, FS2 3, D-back 3, …). Eight cameras moved where a hand was cut off (CAMFIX), looked at | waits for the paints |
| 19 Dec | 7/7b | Tomas "prisijunk pats prie gemini", "daryk". Gemini driven from his Chrome (the built-in browser cannot upload: Gemini's page blocks outside images); the result read back at full size by two 1:1 zooms of the picture, stitched (`gemini_hands/<id>_gemini.png`, 756x1344). Paints in: **D-stand** (try 1 lengthened the sleeves to the wrist and lost Don's bare forearm: Don's prompt now says the bare forearm stays; try 2 kept it), **D-sleep**, **F5**, **D-fists**. `rv_gemini_work.cut()` (aligned by ECC, tone-matched, the base drawn the film's way: the rig without hands, no cut-out) and `rv_gemini_hands` POSES_ON / install_poses / paste_pose (the cut-out in the rig's coordinates; the gate drops pasted hands, in-frame only; the robot screen's little Don excluded). D-stand on in the film: 14 stills changed (11 of script v9), gate 0; sheet sent | superseded by 20 Dec |
| 19 Dec | 7 | Tomas: "Dad rankos daug buvo sugeneruota gemini" → checked first: The Big Bang's W2 (Father at rest, `dh_cast.father` "stand" at 0.581672, the same rig and scale), CTM 1.7's point (D6), his library A–D + fix. Tomas "Taip, imk": **F5 = The Big Bang W2**, only Father's two boxes, split per hand (`F5_cut_L/R.png`), each hand moved onto E16's own wrist point (pose (-6,0,6,0) vs W2's (-8,0,8,0): ~2 units at the wrist), the light W2 rim taken off (erode to the ink). `rv_gemini_hands.install_father` (opt-in F5). 6.1, 6.3a, 6.7b, 6.9 changed; gate 0. My own E16 F5 paint kept as `F5_gemini_e16_unused.png`. Rule added: before a new paint, look in The Big Bang's and CTM's cut-outs, then the library | "tinka" 20 Dec |
| 19–20 Dec | 7b | Tomas: D-stand try 2 "netinka, į šonus įsirėmusios". Try 3 with library D1 as reference: fingers curled in, forearm short again: stopped after two failed tries, options A/B/C put to him. Tomas "a": **D-stand = try 1** (hands hang free, a gap to the vest; the sleeves reach the wrist like library D1). Cut, rebuilt: 14 stills changed, gate 0. Tries kept: `D-stand_gemini_try1_sleeves/try2_pressed/try3_bottom.png`. Tomas "tinka" (20 Dec) on D-stand A and F5 → committed | "tinka" |
| 20 Dec | 7b | Tomas "daryk": **D-sleep** (1.1a, 1.1c, 1.1b1, 7.1b0–b2, 7.2) and **D-fists** (6.7, 6.7b, 6.9, 6.10b) in the film. `rv_gemini_hands`: `DON_POSES` (rig pose + hands → pose id), the cut-out laid through the work frame's own matrix (`poses.json` "mat": Don asleep is drawn in a turned frame), in-frame = either hand. 11 stills changed, gate 0, 7.2 = 1.1a byte-equal. Tomas "taip" → committed | "tinka" |
| 20 Dec | 7 | **F4** (4.2b a/b) = The Big Bang W2 hands again, each turned at the wrist by the forearm's change from F5 (8°; `FATHER_POSES`, `_turn`); his other hand is behind Don's and is left out (`FATHER_USE`: laid together, the fingers tangled). Only 4.2b a/b changed, F5 stills unchanged, gate 0. Tomas "tinka" | "tinka" |
| 20 Dec | 7 (G1) | **F3** (1.7a, 1.7b, 6.10a) = a new Gemini paint, the work frame plus his library cell A5 (one note pinched) as reference: the raised hand closes on the cord, the other hangs with the ring. In `s17` both rig hands are freed and the cut-out is laid last, over the cord and the ticket (`poses.json` F3 anchor + "mat"). 3 stills changed, gate 0. Tomas "tinka" | "tinka" |
| 20 Dec | 7 (G1) | **F3h** (1.7h, the hop) = a new Gemini paint (library A5 reference): the thumb in front of the ticket's right edge, the index behind, the words whole; laid inside the hop's lean, over the ticket. 1 still changed, gate 0. Tomas "tinka"; branch pushed | "tinka" |
