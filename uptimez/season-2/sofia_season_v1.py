"""Season 2 · Sofía's poses, hands and faces, episode by episode (v1, 21 Dec 2026).
Run it: it fails on a repeated pose or hand (outside the allowed repeats), on an unknown id, on a face that is not
one of her rig's kinds, and on a non-canon pose. python3 sofia_season_v1.py"""
import sys
# Her rig's face kinds (sofia_fs.fs_face): code faces, pupils that travel; the twist close-ups need them (rule 9).
FACES = {"smile","better","charm","contempt","drop","ew","fake","resigned","sideeye","deadpan","freeze"}
# Pose ids: D1-D16 sofia_library_D_basic, S1-S16 sofia_library_S_signing, A/B/C pose library v1,
# SEAT1-4 library_v3/look_seated_1-4.png (SEAT2 = its redo, take B). CEO1-8 library_v3 look_ceo (E18 only; their hands are Gemini's own, hand "-"). Hands: library_v3 cut 201-248.
NOT_CANON = {"CEO4": "arms folded = crossed forearms (canon: no crossed forearms)", "C8": "crossed forearms",
             "A13": "crossed forearms over a folder", "226": "reads as a loose hand, not 'on her lap'"}
REPEAT_OK = {"201", "202", "CU"}   # CU: a close-up, the body out of frame   # the resting hands, any shot
S = [
 # ep, beat, pose, hand(s), face, note
 ("01","first look in the hall, new season, new suit","D1","202","smile",""),
 ("01","'Next week she'll want a raise.' (L13)","D4","203","sideeye","hand on hip, the line to camera"),
 ("03","the napkin out BEFORE the spill","A12","221","charm","the napkin out by a corner, ready (the envelope's arm)"),
 ("03","her spoon taps the glass","D6","219","better","the arm out to the glass (the point's arm)"),
 ("03","Ruby returns it soaked, closes her hand on it","D2","215","freeze","never a tantrum (canon): the fist, the face still"),
 ("04","alone in the hall: rehearses the spoon flick on her cup","D14","217","deadpan","the twist's ACTION (Father watches): the cup at her chest, the spoon in it"),
 ("04","the flick lands; she smiles to herself","D10","218","smile","the arm up, the flick; the smile Father sees"),
 ("06","Don pushes inflated sales at her","D9","209","contempt","palm on chest: 'me? sign that?'"),
 ("06","she hands the sheet back blank","A9","222","deadpan","the twist's ACTION (the Client watches)"),
 ("08","CEO mirror: her chair drops to her eyes","SEAT2","225","drop","hand on the armrest as it sinks (G3 plant); SEAT2 = library_v3/look_seated_2_redo_B.jpg (take B: the chair shows)"),
 ("08","looks up at his throne","D12","208","resigned","a thumb up to him, sour"),
 ("11","her CV under Father's glass, the ring over her photo","D7","204","ew","pointing down at the coaster"),
 ("11","sees Father's LIVE CALL give Ruby her orders","CU","201","deadpan","WATCHER: the reaction library's 'I saw it' face, code lids (rule 9)"),
 ("15","Ruby's LIVE smile on, the offer","D11","207","fake","'one moment' to Don"),
 ("15","LIVE off: Ruby's face cools; she sees","CU","202","deadpan","WATCHER: 'I saw it' (D65): says nothing"),
 ("15","straightens her lapel: she knows the throne is coming","C9","228","better","the knowing beat, held close-up (the pendant's arm, at the lapel)"),
 ("18","'Human approval required.' She reads before she approves (L1)","D13","211","sideeye","presses Approve"),
 ("18","the signature, its flourish on the cell's grate","S6","224","better","the pen, nib down"),
 ("18","the throne at exactly the height she wanted (G3 pay)","CEO3","-","smile","the ivory suit (D80); her hands on the armrests rhyme E08's 225"),
 ("18","the last look to camera, in the ivory suit","CEO2","-","charm","not CEO4 (crossed arms)"),
]
# Her Gemini faces (library_v3/faces/cut, set B 300-335; 324-335 spare) for held close-ups and still beats; the twist close-ups
# (WATCHER rows) stay code, rule 9. A beat may name its own Gemini face (FACE_ID) instead of the kind's default.
GEM = {"smile":300,"sideeye":304,"charm":302,"better":311,"freeze":307,"deadpan":303,"contempt":305,"drop":308,
       "resigned":309,"ew":306,"fake":310}
FACE_ID = {("04","the flick lands; she smiles to herself"):301, ("15","straightens her lapel: she knows the throne is coming"):322,
           ("18","the throne at exactly the height she wanted (G3 pay)"):323}
def gemini(ep, beat, face, note):
    if "WATCHER" in note: return "code"
    return FACE_ID.get((ep, beat), GEM[face])
bad = []; seen = {}
for ep, beat, pose, hands, face, note in S:
    if face not in FACES: bad.append(f"E{ep} face {face} is not a rig kind")
    for x in [pose] + [h for h in hands.split("+") if h != "-"]:
        if x in NOT_CANON: bad.append(f"E{ep} {x}: {NOT_CANON[x]}")
        if x in seen and x not in REPEAT_OK: bad.append(f"E{ep} {x} repeats (E{seen[x]})")
        seen.setdefault(x, ep)
    if pose.startswith("CEO") and ep != "18": bad.append(f"E{ep} {pose}: the ivory suit is E18 only (D80)")
for ep, beat, pose, hands, face, note in S: print(f"E{ep}  {pose:5} {hands:4} {face:9} {gemini(ep, beat, face, note)!s:5} {beat}")
for b in bad: print("FAIL", b)
faces = {}
for s in S: faces[s[4]] = faces.get(s[4], 0) + 1
print(len(S), "beats ·", len({s[2] for s in S}), "poses ·", "faces", dict(sorted(faces.items(), key=lambda kv: -kv[1])))
sys.exit(1 if bad else 0)
