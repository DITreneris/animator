# The Big Bang: where Runway (19 Dec, v1)

Tomas, 19 Dec: "analize our film, find the places, where we need runway generation for better quality". Read from
script v5 (`src/bb_scenes.py`) and shot plan v3, after the opening (1.1–1.2) was made from two Runway takes.

**The method that worked (the opening):** our canon key frame (the rig, the set, the cigar in the mouth's corner) →
Gemini paints the hands on it (the canon's way for a pose not cut out yet) → cut out → Runway (Seedance 2.6, first and
last frame; it takes no middle frame) → `bb_lips.py`-style pixel fixes → `bb_opening.py`-style speed per piece.
Seedance 2.6 at 720p: 4 s = 128 credits, 8 s = 256 (the agent picks it; 4 s is its shortest). Balance after the
opening: 1,262.

**What stays ours:** shots that carry a spoken line (a mouth the bubble points at; Runway moves mouths), the inserts
drawn by code (the dial, the flash), the cut gags (the chair that moved between two cuts), the 16-frame smoke cycle.

## Runway: the physical shots (motion is the joke, or the physics)

| Priority | Shot | Why Runway | Keys (first → last) | Length, credits |
|---|---|---|---|---|
| 1 | **8.1 + 8.3** the burst, the room mid-blow | the bang is the film's title; a drawn burst is three stills | machine red → room in smoke (CCTV framing kept ours) | 4 s, 128 |
| 1 | **9.4** the Client walks past Pam, stops at the shoes, takes Father by the arm | 3.4 s of walking and a hand on an arm: the hardest rig shot (legs, hands) | Client at Pam → Client's hand on Father's arm | 4 s, 128 |
| 1 | **9.3** Pam walks through the smoke spraying the extinguisher | a walk + a spray in smoke | Pam at the left edge → Pam mid-room, spraying | 4 s, 128 |
| 2 | **2.1** Don tears his tape, balls it, drops the wad at his feet | a hand job (tear, crumple, drop) no row covers | Don holding the tape's end → the wad at his shoes | 4 s, 128 |
| 2 | **2.2 + 3.1** the machine puffs steam at the Client, he leans out of its line; it shudders | steam and a lean: E16's reflex, alive | Client mid-step at the counter → leaned out, steam past | 4 s, 128 (one take, two cuts) |
| 2 | **9.1 + 9.2** smoke settles on the gold throne, the APPROVED page drifts onto its seat; Don's smoking shoes and the wad | smoke and a falling page; a still of smoke is dead | room in smoke → smoke thin, page on the seat; shoes with smoke | 4 s, 128 (+ the shoes as a cut-out loop from it) |
| 3 | **5.2** the robot rolls to the socket, the gripper stops an inch short | a roll and a held reach | robot at its station → gripper at the plug | 4 s, 128 |
| 3 | **6.2** Pam crosses the tape | a walk across the line (legs rules: the stance foot planted) | Pam at the tape → past it | 4 s, 128 |
| 3 | **10.1** the establishing shot, smoke from the 6th floor | moving smoke on the building (the Gemini still brief stays the key) | the building, smoke starting → the column risen | 4 s, 128 |

**Total:** priority 1 = 384 credits, 1 + 2 = 768, all = 1,152 (of 1,262).

## Maybe later (rig first, Runway only if the people test says it does not read)

4.1 Sofía's card to the robot (the card is a canon hold: `sheet_hold`), 2.4 / 5.4 Don's finger along the page,
7.1 Don signing (a pen job: `pinch`).

## Stays ours

1.3, 2.3, 5.1, 5.3, 9.5, 10.2 (lines: the bubble needs the drawn mouth), 3.1i, 5.5 (the dial insert), 8.2 (the white
flash), 3.2/3.3 (the chair cut gag), 6.3 (the visor insert), 7.2/7.3 (looks across a cut).

**Order:** one scene at a time, as the opening (Tomas: "darom scena po scenos"): keys → Gemini hands → Runway → fixes
→ that scene's preview only, then the next.
