# Approved. (E16): camera and blocking audit v1 (21 Dec, rough cut v1; Tomas: "people jump around in places")

Method: at every one of the 52 cuts, the film's own drawing of the last frame of shot A and the first frame of shot B
(each act's `beats`, as rendered) gives each person's head in the room (world units) and on the screen (px at
540). A cut is flagged when:
- **WORLD-MOVE:** someone changes place in the room by more than 15 units, with no move seen;
- **SCREEN-JUMP:** the two shots are nearly the same size (0.8–1.25×) and someone shifts more than 20 px (a jump cut);
- **ORDER-FLIP:** two people swap sides on screen (none found: every camera is on the same side).

Script: `/home/claude/audit_cam/cuts.py` (to go into the build as a gate). Sheet: `cuts_flagged.png`.

## 1. What jumps

| Cut | What the viewer sees | Measured | Kind |
|---|---|---|---|
| **1.4a → 1.4b** | Father ends his walk left, in front of the throne; on the cut he stands right, at his chair. Don shifts with him | Father 66 units / 98 px; camera 1.85 → 1.70 | WORLD-MOVE + jump cut |
| **1.7h → 1.7a** | Father jumps on the same T camera (the hop / pull keys) | 22 units / 57 px, same size | jump cut |
| **5.1 → 5.2** | the robot is in the plant corner by Sofía, then beside Father in one cut ("it rolls the last 24 units": the other ~380 are never seen) | 402 units | WORLD-MOVE (teleport) |
| **5.9 → 5.10** | Don stands in front of the throne, then on the cut he is at its left with his palm on its back | 114 units / 140 px; 1.70 → 1.50 | WORLD-MOVE + jump cut |
| **5.10 → 6.1** | Father sitting → standing by the throne; Don shifts. Two almost identical wides (1.50 / 1.75) | 38 / 30 units, ~35 px | jump cut (Father's rise unseen) |
| **6.4 → 6.5** | 6.4's push in ends at 3.2×, 6.5 opens at 2.6×: a pull back on the cut, Don slides 92 px | 0 units / 92 px | jump cut |
| **6.6 → 6.7** | Don steps 18 units right (DON_6 → DON_6R) on a near-same close (2.6 → 2.0) | 18 units / 68 px | WORLD-MOVE + jump |
| **6.7b → 6.9** | two near-identical wides (1.80 / 1.75): everyone shifts ~40 px | 36–41 px | jump cut |
| 6.9 → 6.10a, 6.10a → 6.10b, 7.1a → 7.1b, 1.7b → 2.1 | moves in time (he crosses to the tag, he leaves, he lies down, he sits down). The size changes ≥ 1.4× | 76–138 units | elliptical cuts: read as ellipses. Keep, check on cold viewers |

## 2. Why (what correlates)

1. **There is no camera map.** The room's master wide exists in **seven versions**: (520,400,1.70) for 1.1b–2.3, 5.2, 5.9; (505,415,1.85) 1.4a; (500,380,1.50) 5.10; (462,380,1.75) 6.1, 6.9; (452,360,1.80) 6.7b; (450,344,1.80) 7.1a; (424,380,1.41) 6.3a; and (520,374,1.26) 6.10b. Each act picked its own numbers, a few % and a few dozen units apart. Two "almost the same" wides back to back are a jump cut, every time (5.9 → 5.10 → 6.1, 6.7b → 6.9). The same holds for the motion layer: a push or a drift that ends at another size than the next shot opens (6.4 → 6.5).
2. **Blocking is per shot, not per scene.** Positions are constants scattered over the act modules (DON_52, DON_510, DON_6, DON_6R, FATHER_6, ROBOT_AT, STATION, ROBOT_51...). Nothing checks that a person is where the last shot left them. The set gate (`set_gate.py`, CLAUDE.md "a person somewhere else after a cut") is not run on the film.
3. **Moves happen between shots.** The robot's roll (5.1 → 5.2), Don's step to the throne (5.9 → 5.10) and Father's rise (5.10 → 6.1) happen off screen on a cut between two similar framings. A move between shots reads as a teleport unless the size or the angle changes clearly.
4. **Today's 5.1 change adds one more:** the robot's station is 234 in 2.5 and 152 in 5.1 (Tomas b kept 2.5's camera).

## 3. Fix plan (proposed)

**A. One camera map** (`rv_cams.py`). Named setups: W (the master), W6 (the throne group of Act VI), T (the throne), R (the plant corner), E (Pam / the counter), L (the wide of 6.10b), plus closes and inserts. Every shot names its setup. A cut between two setups must change size by ≥ 1.4× or change angle; within one setup the numbers are identical.
- W = (520, 400, 1.70) for 1.4a, 1.4b, 2.1, 2.3, 5.2, 5.9 and 5.10 (5.10's 1.50 merged).
- W6 = one value for 6.1, 6.3a, 6.7b, 6.9 and 7.1a.

**B. One blocking table** (who stands where, beat by beat) and the cut audit as a gate. It fails on an unlisted WORLD-MOVE and on any SCREEN-JUMP. Moves across cuts are listed with their reason (as SET_MOVES).

**C. The eight cuts:**
- **1.4a:** Father's walk ends on his chair mark (536), not in front of the throne. The `toward` walk's end point changes; 1.4b is unchanged.
- **1.7h → 1.7a:** match his position in the two keys (the hop lands where the pull starts).
- **5.1 → 5.2:** 5.2 opens with the robot rolling in from the left edge (or 5.1 → 5.2 becomes a size change: 5.2 opens on the wide). Recommend: rolling in.
- **5.9 → 5.10:** in 5.9 Don already stands at the throne's left (362), where 5.10 needs him. Recommend: 5.9's blocking.
- **5.10 → 6.1:** both on W (6.1 opens wider than 5.10's close; Father's rise is the act break).
- **6.4 → 6.5:** 6.5 opens at the size where 6.4's push ends (3.2), or 6.4 ends at 2.6.
- **6.6 → 6.7:** Don stays on DON_6R from 6.5 to 6.7 (one mark).
- **6.7b → 6.9:** the same W6.
- **2.5 / 5.1:** one robot station (the 5.1 value, 152) for both, if 2.5's camera allows it; else 5.1's camera changes.

Order: A and B first (they prevent the next jump); then C; then Acts I, V and VI re-rendered and the rough cut v2. Elliptical cuts are left as they are and go to the cold viewers.

## 4. Done (21 Dec, Tomas "proceed") → rough cut v2

| Fix | What changed | Result |
|---|---|---|
| **A. camera map** `rv_cams.py` | setups W (520,400,1.70) for 1.1b–1.4b, 2.1, 2.3 and 5.2; F9 (5.9 cutaway on Father); W5 (5.10); C61 (6.1: Don and the robot in the throne, the portrait out); D6 (6.4's push end, 6.5–6.7); WX (480,382,1.30) for 6.9. A run of shots on one setup drifts as one shot. 6.4 and 6.9 don't drift | W6 (1.40) was tried for 6.7b: too small, Pam half in, the logo cut, so 6.7b keeps its two-shot. WX at 1.05 showed the set's lower edge: the set is ~760 units tall, so 1.27 is the widest it holds |
| **B. cut gate** `rv_cut_gate.py` | WORLD-MOVE / SCREEN-JUMP / ORDER-FLIP at every cut, from the film's own drawings; ellipses listed in MOVES with their reason | validated: with the map off it catches 1.4a→1.4b and 6.7b→6.9. Now 0 faults |
| **edge check** `edge_band` v2 | a light band at the bottom is now also measured against the floor at 2/3 of the height (a band thicker than 60 px was missed) | caught v2's 6.1 / 6.9 (WX 1.05) and v1's 6.10b; dark counters pass (3.4b). The whole of rough cut v2: 0 |
| 1.4a | the walk ends on 1.4b's mark (536). He enters where v4 entered (670), with a shorter walk | 0 px on the cut |
| 5.9 | F9: Father alone in his chair (the chair's physics now seen). Don's step to the throne happens behind it | 5.8b → 5.9 → 5.10 |
| 5.10 → 6.1 | W5 → C61 (1.5×) | no near-same wides |
| 6.4 → 6.5 | the push ends exactly on D6 | 0 px |
| 6.6 → 6.7 | Don stays on DON_6 | 0 px |
| 6.7b → 6.9 | two-shot 1.8 → wide 1.3 | size change |

Left as listed ellipses: 1.7h→1.7a (the hop), 1.7b→2.1, 5.1→5.2 (the robot's roll), 6.9→6.10a, 6.10a→6.10b, 7.1a→7.1b, and the robot's station 2.5 / 5.1 (Tomas b). They go to the cold viewers.
